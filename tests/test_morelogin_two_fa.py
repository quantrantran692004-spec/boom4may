import threading
import unittest
import base64
from unittest.mock import Mock, patch

from amazon_android import two_fa_setup_flow as flow
from amazon_android.cloud import CloudPhone
from amazon_android.core import ToolError
from amazon_android.post_menu import AttemptDeadline, RegistrationState
from amazon_android.runner import AccountData, RunJob


def node(text, bounds='[20,100][300,140]'):
    return {'text': text, 'bounds': bounds, 'class': 'android.widget.TextView'}


class MoreLoginTwoFATests(unittest.TestCase):
    def setUp(self):
        self.phone = CloudPhone('127.0.0.1:5001')
        self.stop = threading.Event()
        self.deadline = AttemptDeadline(None)
        self.reader = Mock(serial=self.phone.serial, relay_owner_pid=99)
        self.state = RegistrationState(flow_mode='create', morelogin_country_fallback=True)
        self.job = RunJob(0, 'batch', None, account=AccountData('12025550123', 'Example', 'password', 'https://example.com/'))

    def test_each_reader_uses_correct_morelogin_serial_and_cold_start_budget(self):
        self.reader.call.return_value = [node('Account')]
        with patch('amazon_android.isolated_reader.current', return_value=self.reader):
            flow._read_text(self.phone, self.deadline, self.stop)
            flow._read(self.phone, self.deadline, self.stop, navigation=True)
            flow._read(self.phone, self.deadline, self.stop, visual=True)
            flow._read_hierarchy(self.phone, self.deadline, self.stop)
        self.assertEqual([(c.args[0], c.args[1]) for c in self.reader.call.call_args_list],
                         [('visual_text', 45), ('navigation', 35), ('visual', 45), ('hierarchy', 35)])

    def test_swarmote_reader_keeps_existing_paths(self):
        self.reader.relay_owner_pid = None
        with patch('amazon_android.isolated_reader.current', return_value=self.reader), \
             patch.object(flow, '_read_text_region', return_value=[]) as text_read, \
             patch.object(flow, '_marketplace_read', return_value=[]) as nav, \
             patch.object(flow, '_account_read_hierarchy', return_value=[]) as hierarchy:
            flow._read_text(self.phone, self.deadline, self.stop)
            flow._read(self.phone, self.deadline, self.stop, navigation=True)
            flow._read_hierarchy(self.phone, self.deadline, self.stop)
        self.reader.call.assert_not_called()
        text_read.assert_called_once()
        nav.assert_called_once()
        hierarchy.assert_called_once()

    def test_uncertain_tap_does_not_advance_or_tap_again_until_next_screen(self):
        step = flow.build_steps(self.phone, self.state)[6]
        target = node('Turn on')
        with patch.object(flow, '_wait_target', return_value=([target], target)), \
             patch.object(flow, '_foreground'), \
             patch.object(flow, '_tap', side_effect=ToolError('uncertain')) as tap, \
             patch.object(flow, '_read_with_fallback', side_effect=[[target], [node('Get Started')]]):
            with self.assertRaises(ToolError):
                step.action(self.job, self.deadline, self.stop)
            self.assertNotIn(7, self.state.two_fa_setup_done)
            with self.assertRaises(ToolError):
                step.action(self.job, self.deadline, self.stop)
            step.action(self.job, self.deadline, self.stop)
        tap.assert_called_once()
        self.assertIn(7, self.state.two_fa_setup_done)

    def test_reconcile_only_with_instructed_next_screen(self):
        labels = {1: 'Account', 2: 'Login & security', 4: 'Set a password', 5: 'Save password',
                  6: '2-step verification', 7: 'Get Started',
                  8: 'Use an authenticator app', 9: 'How to add a text code?',
                  11: "Don't require OTP on this browser"}
        for number, label in labels.items():
            with self.subTest(number=number):
                self.assertTrue(flow._next_setup_screen_visible(number, [node(label)]))
                self.assertFalse(flow._next_setup_screen_visible(number, [node('Unrelated')]))
        self.assertTrue(flow._next_setup_screen_visible(3, [node('Enter verification code'), node('Submit code')]))
        self.assertFalse(flow._next_setup_screen_visible(10, [node('Enter OTP')]))

    def test_resume_security_overview_scrolls_without_repeating_tap(self):
        overview = [node('Login & Security'), node('Primary mobile number:'), node('Passkey')]
        password = [node('Password', '[20,200][110,225]'), node('Create', '[200,200][280,225]')]
        self.state.two_fa_setup_sent.add(3)
        with patch.object(flow, '_read_with_fallback', side_effect=[overview, overview, password]), \
             patch.object(flow, '_scroll') as scroll, patch.object(flow, '_tap') as tap, \
             patch.object(self.stop, 'wait', return_value=False):
            flow.build_steps(self.phone, self.state)[2].action(self.job, self.deadline, self.stop)
        scroll.assert_called_once()
        tap.assert_not_called()
        self.assertIn(3, self.state.two_fa_setup_done)

    def test_opened_text_key_with_duplicate_heading_is_not_tapped_again(self):
        expanded = [node('How to add a text code?', '[20,100][250,120]'),
                    node('How to add a text code?', '[20,300][250,320]'),
                    node('JBSW Y3DP EHPK 3PXP', '[25,200][250,220]')]
        step = flow.build_steps(self.phone, self.state)[9]
        with patch.object(flow, '_read_with_fallback', return_value=expanded), \
             patch.object(flow, '_tap') as tap, patch.object(flow, '_wait_target') as wait:
            step.action(self.job, self.deadline, self.stop)
        self.assertIn(10, self.state.two_fa_setup_done)
        tap.assert_not_called()
        wait.assert_not_called()

    def test_duplicate_heading_without_readable_key_does_not_skip(self):
        expanded = [node('How to add a text code?', '[20,100][250,120]'),
                    node('How to add a text code?', '[20,300][250,320]')]
        self.assertFalse(flow._expanded_key_screen(expanded))

    def test_twelve_morelogin_phones_use_own_password_and_key_through_finish(self):
        for index in range(12):
            with self.subTest(index=index):
                phone = CloudPhone(f'127.0.0.1:{5001 + index}')
                state = RegistrationState(flow_mode='create', morelogin_country_fallback=True)
                secret = base64.b32encode(f'example-key-{index:02d}'.encode()).decode().rstrip('=')
                job = RunJob(index, 'batch', None, account=AccountData('1', 'Example', f'password-{index}', 'https://example.com/'))
                entries, clicks = [], []
                def target(_p, label, _d, _s, **_kwargs):
                    return [node(label)], node(label)
                def type_once(active_phone, _deadline, _stop, _state, kind, value):
                    entries.append((active_phone.serial, kind, value))
                with patch.object(flow, '_read', return_value=[]), \
                     patch.object(flow, '_account_tab', return_value=node('person')), \
                     patch.object(flow, '_wait_target', side_effect=target), \
                     patch.object(flow, '_wait_login_security', return_value=([], node('Login & security'))), \
                     patch.object(flow, '_read_with_fallback', return_value=[]), \
                     patch.object(flow, '_password_action', return_value=node('Create')), \
                     patch.object(flow, '_read_text', return_value=[node(secret)]), \
                     patch.object(flow, '_qr_key_from_image', return_value=''), \
                     patch.object(flow, 'cloud_screenshot', return_value=b''), \
                     patch.object(flow, '_type_once', side_effect=type_once), \
                     patch.object(flow, '_dismiss_keyboard'), \
                     patch.object(flow, '_checkbox', return_value=(node('box'), False)), \
                     patch.object(flow, '_foreground'), \
                     patch.object(flow, '_tap', side_effect=lambda p, n, d: clicks.append((p.serial, n['text']))), \
                     patch.object(flow.time, 'time', return_value=900):
                    for step in flow.build_steps(phone, state)[:13]:
                        step.action(job, self.deadline, self.stop)
                self.assertEqual(state.two_fa_secret, secret)
                self.assertEqual(entries[0], (phone.serial, 'password', job.account.password))
                self.assertEqual(entries[1][0:2], (phone.serial, 'otp'))
                self.assertEqual(clicks[-1], (phone.serial, 'Got it. Turn on Two-Step Verification'))
                self.assertEqual(state.two_fa_setup_done, set(range(1, 14)))


if __name__ == '__main__':
    unittest.main()
