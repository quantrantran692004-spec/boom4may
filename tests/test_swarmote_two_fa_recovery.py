import threading
import unittest
from unittest.mock import Mock, patch

from amazon_android import two_fa_setup_flow as flow
from amazon_android.cloud import CloudPhone
from amazon_android.core import ToolError
from amazon_android.post_menu import AttemptDeadline, PostMenuSession, RegistrationState
from amazon_android.runner import AccountData, RunJob


def node(text, bounds='[20,100][280,125]'):
    return {'text': text, 'bounds': bounds, 'class': 'android.widget.TextView'}


class SwarmoteTwoFARecoveryTests(unittest.TestCase):
    def setUp(self):
        self.phone = CloudPhone('127.0.0.1:5002')
        self.state = RegistrationState(flow_mode='create')
        self.job = RunJob(1, 'batch', None, account=AccountData('12025550123', 'Example', 'password', 'https://example.com/'))
        self.deadline = AttemptDeadline(None)
        self.stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        self.history = [node('Your Browsing History')]
        self.account = [node('Account')]
        self.password = [node('Password', '[20,200][110,225]'), node('Create', '[200,200][280,225]')]
        self.passkey = [node('Passkey'), node('Privacy considerations', '[20,350][280,380]')]
        self.set_password = [node('Set a password')]
        self.sms = [node('Enter verification code', '[20,80][280,105]'), node('Submit code', '[20,300][280,330]')]

    def test_step_03_recovers_history_then_confirms_password_before_done(self):
        target = node('Login & security')
        events = []
        def tap(_phone, target, _deadline):
            events.append(('tap', target['text']))
        def adb(_phone, *args, **_kwargs):
            events.append(('back', args[-1]))
        with patch.object(flow, '_wait_login_security', return_value=([], target)) as find, \
             patch.object(flow, '_read_with_fallback', side_effect=[self.history, self.account, self.password]), \
             patch.object(flow, '_foreground'), patch.object(flow, '_tap', side_effect=tap), \
             patch.object(flow, 'cloud_adb', side_effect=adb):
            flow.build_steps(self.phone, self.state)[2].action(self.job, self.deadline, self.stop)
        self.assertEqual(events, [('tap', 'Login & security'), ('back', 'KEYCODE_BACK'),
                                  ('tap', 'Login & security')])
        self.assertEqual(find.call_count, 4)
        self.assertIn(3, self.state.two_fa_setup_done)
        self.assertEqual(self.state.two_fa_history_recovery, '')

    def test_existing_step_04_recovers_the_user_screenshot(self):
        self.state.two_fa_setup_done.add(3)
        self.state.two_fa_setup_sent.add(3)
        target = node('Login & security')
        with patch.object(flow, '_wait_login_security', return_value=([], target)), \
             patch.object(flow, '_read_with_fallback',
                          side_effect=[self.history, self.history, self.account, self.password, self.password, self.password]), \
             patch.object(flow, '_foreground'), patch.object(flow, '_tap') as tap, \
             patch.object(flow, '_wait_password_destination'), patch.object(flow, 'cloud_adb') as adb:
            flow.build_steps(self.phone, self.state)[3].action(self.job, self.deadline, self.stop)
        adb.assert_called_once()
        self.assertEqual(tap.call_count, 2)
        self.assertEqual(tap.call_args_list[0].args[1], target)
        self.assertEqual(tap.call_args_list[1].args[1]['text'], 'Create')
        self.assertIn(4, self.state.two_fa_setup_done)

    def test_step_03_never_claims_done_if_back_does_not_leave_history(self):
        target = node('Login & security')
        session = PostMenuSession('batch', 1, 'q2', registration=self.state)
        with patch.object(flow, '_wait_login_security', return_value=([], target)), \
             patch.object(flow, '_read_with_fallback', return_value=self.history), \
             patch.object(flow, '_foreground'), patch.object(flow, '_tap') as tap, \
             patch.object(flow, 'cloud_adb') as adb:
            session.run(self.job, (flow.build_steps(self.phone, self.state)[2],), lambda *_: None, self.stop)
        self.assertEqual(session.state, 'PAUSED')
        self.assertNotIn(3, self.state.two_fa_setup_done)
        self.assertEqual(self.state.two_fa_history_recovery, 'back_sent')
        self.assertEqual(tap.call_count, 1)
        self.assertEqual(adb.call_count, 1)

    def test_step_03_uses_fresh_target_and_accepts_sms(self):
        stale = node('Login & security', '[20,400][280,430]')
        fresh = node('Login & security', '[20,250][280,280]')
        with patch.object(flow, '_wait_login_security', side_effect=[([], stale), ([], fresh), ([], fresh), ([], fresh)]), \
             patch.object(flow, '_read_with_fallback', return_value=self.sms), \
             patch.object(flow, '_foreground'), patch.object(flow, '_tap') as tap:
            flow.build_steps(self.phone, self.state)[2].action(self.job, self.deadline, self.stop)
        self.assertIs(tap.call_args.args[1], fresh)
        self.assertIn(3, self.state.two_fa_setup_done)

    def test_step_04_waits_for_password_create_to_stop_moving(self):
        moving = [node('Password', '[20,300][110,325]'), node('Create', '[200,300][280,325]')]
        with patch.object(flow, '_read_with_fallback',
                          side_effect=[self.password, moving, moving, moving, self.set_password]), \
             patch.object(flow, '_foreground'), patch.object(flow, '_tap') as tap:
            flow.build_steps(self.phone, self.state)[3].action(self.job, self.deadline, self.stop)
        tap.assert_called_once()
        self.assertEqual(tap.call_args.args[1], moving[1])
        self.assertIn(4, self.state.two_fa_setup_done)

    def test_step_04_recovers_passkey_and_confirms_set_password(self):
        with patch.object(flow, '_read_with_fallback',
                          side_effect=[self.password, self.password, self.passkey,
                                       self.password, self.password, self.set_password]), \
             patch.object(flow, '_foreground'), patch.object(flow, '_tap') as tap, \
             patch.object(flow, 'cloud_adb') as adb:
            flow.build_steps(self.phone, self.state)[3].action(self.job, self.deadline, self.stop)
        self.assertEqual(tap.call_count, 2)
        self.assertEqual([c.args[1]['text'] for c in tap.call_args_list], ['Create', 'Create'])
        adb.assert_called_once()
        self.assertIn(4, self.state.two_fa_setup_done)

    def test_existing_step_05_recovers_the_user_passkey_screenshot(self):
        self.state.two_fa_setup_done.add(4)
        self.state.two_fa_setup_sent.add(4)
        with patch.object(flow, '_read_with_fallback',
                          side_effect=[self.passkey, self.passkey, self.password, self.password, self.set_password]), \
             patch.object(flow, '_wait_target', return_value=(self.set_password, self.set_password[0])), \
             patch.object(flow, '_foreground'), patch.object(flow, '_tap') as tap, \
             patch.object(flow, '_tap_for_transition') as next_tap, patch.object(flow, 'cloud_adb') as adb:
            flow.build_steps(self.phone, self.state)[4].action(self.job, self.deadline, self.stop)
        tap.assert_called_once()
        adb.assert_called_once()
        next_tap.assert_called_once()
        self.assertIn(5, self.state.two_fa_setup_done)

    def test_step_04_started_on_passkey_recovers_instead_of_scrolling_it(self):
        with patch.object(flow, '_read_with_fallback',
                          side_effect=[self.passkey, self.passkey, self.password, self.password, self.set_password]), \
             patch.object(flow, '_foreground'), patch.object(flow, '_tap') as tap, \
             patch.object(flow, '_scroll') as scroll, patch.object(flow, 'cloud_adb') as adb:
            flow.build_steps(self.phone, self.state)[3].action(self.job, self.deadline, self.stop)
        tap.assert_called_once()
        self.assertEqual(tap.call_args.args[1]['text'], 'Create')
        adb.assert_called_once()
        scroll.assert_not_called()
        self.assertIn(4, self.state.two_fa_setup_done)

    def test_step_05_resumes_after_user_already_opened_password_form(self):
        with patch.object(flow, '_read_with_fallback', return_value=[node('Save password')]), \
             patch.object(flow, '_tap_for_transition') as tap:
            flow.build_steps(self.phone, self.state)[4].action(self.job, self.deadline, self.stop)
        tap.assert_not_called()
        self.assertIn(5, self.state.two_fa_setup_done)

    def test_passkey_marker_does_not_match_password_screen(self):
        password_page = self.password + [node('Passkey'), node('Set up', '[200,100][280,125]')]
        self.assertFalse(flow._passkey_page(password_page))
        self.assertTrue(flow._passkey_page(self.passkey))

    def test_security_header_scrolls_to_password_without_back(self):
        header = [node('Login & Security')]
        with patch.object(flow, '_read_with_fallback', side_effect=[header, header, header, self.password]), \
             patch.object(flow, '_scroll') as scroll, patch.object(flow, 'cloud_adb') as adb:
            flow._wait_security_destination(self.phone, self.state, self.deadline, self.stop)
        scroll.assert_called_once()
        adb.assert_not_called()

    def test_security_overview_scrolls_down_immediately_before_password(self):
        overview = [node('Login & Security'), node('Primary mobile number:'),
                    node('Email:'), node('Passkey'), node('Set up')]
        events = []
        def read(*_args):
            events.append('read')
            return overview if len(events) == 1 else self.password
        with patch.object(flow, '_read_with_fallback', side_effect=read), \
             patch.object(flow, '_scroll', side_effect=lambda *_: events.append('scroll')), \
             patch.object(flow, '_tap') as tap:
            flow._wait_security_destination(self.phone, self.state, self.deadline, self.stop)
        self.assertEqual(events, ['read', 'scroll', 'read'])
        tap.assert_not_called()

    def test_step_04_scrolls_when_password_is_below_passkey(self):
        overview = [node('Login & Security'), node('Primary mobile number:'),
                    node('Email:'), node('Passkey'), node('Set up')]
        with patch.object(flow, '_read_with_fallback',
                          side_effect=[overview, self.password, self.password, self.set_password]), \
             patch.object(flow, '_foreground'), patch.object(flow, '_scroll') as scroll, \
             patch.object(flow, '_tap') as tap:
            flow.build_steps(self.phone, self.state)[3].action(self.job, self.deadline, self.stop)
        scroll.assert_called_once()
        self.assertEqual(tap.call_args.args[1]['text'], 'Create')
        self.assertIn(4, self.state.two_fa_setup_done)

    def test_uncertain_security_tap_rechecks_sms_without_tapping_again(self):
        target = node('Login & security')
        with patch.object(flow, '_wait_login_security', return_value=([], target)), \
             patch.object(flow, '_read_with_fallback', return_value=self.sms), \
             patch.object(flow, '_foreground'), patch.object(flow, '_tap', side_effect=ToolError('timeout')) as tap:
            flow.build_steps(self.phone, self.state)[2].action(self.job, self.deadline, self.stop)
        tap.assert_called_once()
        self.assertIn(3, self.state.two_fa_setup_done)

    def test_morelogin_keeps_its_existing_step_03(self):
        self.state.morelogin_country_fallback = True
        target = node('Login & security')
        with patch.object(flow, '_wait_login_security', return_value=([], target)) as find, \
             patch.object(flow, '_wait_security_destination') as confirm, \
             patch.object(flow, '_foreground'), patch.object(flow, '_tap'):
            flow.build_steps(self.phone, self.state)[2].action(self.job, self.deadline, self.stop)
        find.assert_called_once()
        confirm.assert_not_called()


if __name__ == '__main__':
    unittest.main()
