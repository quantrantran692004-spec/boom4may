import threading
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from amazon_android import account_flow as flow
from amazon_android.cloud import CloudPhone
from amazon_android.core import ToolError
from amazon_android.post_menu import AttemptDeadline, PostMenuSession, PostMenuStep, RegistrationState, RecoverableStepError
from amazon_android.random_prefix import build_random_steps
from amazon_android.runner import AccountData, RunJob


def node(text, bounds='[20,20][200,50]', kind='android.widget.TextView'):
    return {'text': text, 'bounds': bounds, 'class': kind}


class MoreLoginRegistrationTests(unittest.TestCase):
    def setUp(self):
        self.phone = CloudPhone('127.0.0.1:5001')
        self.job = RunJob(0, 'batch', None, account=AccountData(
            '12025550123', 'Example User', 'password', 'https://example.com/'))
        self.state = RegistrationState(flow_mode='create', morelogin_country_fallback=True)
        self.deadline = AttemptDeadline(None)
        self.stop = threading.Event()
        self.form = [node('Sign in or create account'), node(flow.PHONE_FIELD),
                     node('US +1'), node('2025550123', kind='android.widget.EditText')]
        self.button = node('Continue', '[25,200][300,245]')
        self.action = next(step.action for step in flow.build_common_steps(
            self.phone, lambda _: None, registration=self.state) if step.name.startswith('b7 '))

    def test_country_reader_can_initialize_morelogin_backend(self):
        for owner, expected in ((99, 35), (None, 12)):
            with self.subTest(owner=owner), \
                 patch('amazon_android.isolated_reader.current',
                       return_value=Mock(relay_owner_pid=owner, call=Mock(side_effect=ToolError('no visual')))), \
                 patch.object(flow, '_read_nodes', return_value=self.form) as read:
                flow._country_nodes(self.phone, self.deadline, self.stop)
                self.assertEqual(read.call_args.args[1].seconds, expected)

    def test_morelogin_validates_all_proxy_rows_before_start(self):
        from amazon_android.batch_state import BatchDraft
        from amazon_android.desktop import Window
        from amazon_android.settings import AppSettings
        window = Window.__new__(Window)
        window.settings = AppSettings(morelogin_enabled=True)
        window.registry = Mock()
        window.draft = BatchDraft(proxy_count=2, account_count=0)
        window.count = Mock(get=Mock(return_value='2'))
        window.values = [{key: Mock(get=Mock(return_value=value)) for key, value in {
            'host': f'proxy{i}.example', 'port': '1080', 'username': 'user',
            'proxy_password': 'secret'}.items()} for i in range(2)]
        window.values[1]['host'].get.return_value = ''
        self.assertIn('Máy 2', window._input_issue())
        window.values[1]['host'].get.return_value = 'proxy1.example'
        self.assertEqual(window._input_issue(), '')

    def test_country_budget_allows_cold_morelogin_fast_backend(self):
        phone = CloudPhone(self.phone.serial, relay_owner_pid=99)
        with patch.object(flow.ui_backend, 'ready', return_value=False), \
             patch.object(flow.ui_backend, 'read_tree', return_value='<hierarchy/>') as fast, \
             patch.object(flow, '_parse_ui_nodes', return_value=[node('Country/region code')]), \
             patch.object(flow, 'cloud_adb') as adb:
            flow._read_hierarchy(phone, AttemptDeadline(35), self.stop)
        fast.assert_called_once_with(phone)
        adb.assert_not_called()

    def test_b7_hides_confirmed_keyboard_and_rechecks_form_before_continue(self):
        with patch.object(flow, '_registration_nodes', side_effect=[self.form + [self.button], self.form + [self.button]]), \
             patch.object(flow, '_keyboard_visible', return_value=True), \
             patch.object(flow, 'cloud_adb') as adb, \
             patch.object(flow, '_tap_for_transition') as tap, \
             patch.object(flow, '_wait_screen'), patch.object(self.stop, 'wait', return_value=False):
            self.action(self.job, self.deadline, self.stop)
        self.assertEqual(adb.call_args.args[1:], ('shell', 'input', 'keyevent', 'KEYCODE_BACK'))
        tap.assert_called_once_with(self.phone, self.button, self.deadline)
        self.assertTrue(self.state.morelogin_b7_continue_sent)

    def test_b7_uses_fresh_visual_form_when_tree_omits_continue(self):
        with patch.object(flow, '_registration_nodes', return_value=self.form), \
             patch.object(flow, '_keyboard_visible', return_value=False), \
             patch.object(flow, '_read_login_sms_visual', return_value=self.form + [self.button]), \
             patch.object(flow, '_tap_for_transition') as tap, patch.object(flow, '_wait_screen'):
            self.action(self.job, self.deadline, self.stop)
        tap.assert_called_once_with(self.phone, self.button, self.deadline)

    def test_b7_visual_wrong_phone_does_not_tap(self):
        other = self.form[:-1] + [node('2025559999', kind='android.widget.EditText'), self.button]
        with patch.object(flow, '_registration_nodes', return_value=self.form), \
             patch.object(flow, '_keyboard_visible', return_value=False), \
             patch.object(flow, '_read_login_sms_visual', return_value=other), \
             patch.object(flow, '_tap_for_transition') as tap:
            with self.assertRaisesRegex(ToolError, 'không khớp'):
                self.action(self.job, self.deadline, self.stop)
        tap.assert_not_called()

    def test_country_prefers_current_visible_rows_to_old_tree(self):
        visible = [node('Country/region code'), node('Uruguay +598'), node('Vietnam +84')]
        reader = Mock(relay_owner_pid=99, call=Mock(return_value=visible))
        with patch('amazon_android.isolated_reader.current', return_value=reader), \
             patch.object(flow, '_read_nodes') as read:
            self.assertEqual(flow._country_nodes(self.phone, self.deadline, self.stop), visible)
        read.assert_not_called()
        self.assertEqual(reader.call.call_args.args[0], 'visual')

    def test_country_uruguay_view_moves_gently_toward_us_and_reads_again(self):
        visible = [node('Country/region code'), node('Uruguay +598'), node('Vietnam +84')]
        us = node('United States +1', '[20,100][200,140]')
        with patch.object(flow, '_scroll_up') as scroll, \
             patch.object(flow, '_country_nodes', return_value=[node('Country/region code'), us]), \
             patch.object(self.stop, 'wait', return_value=False):
            self.assertEqual(flow._find_scrolling(self.phone, 'United States +1', self.deadline,
                                                  self.stop, country_list=True, nodes=visible,
                                                  country_state=self.state), us)
        self.assertTrue(scroll.call_args.kwargs['reverse'])
        self.assertFalse(scroll.call_args.kwargs['first_reverse_triple'])

    def test_b6_reveals_partly_hidden_us_even_after_reverse_started(self):
        header = node('Country/region code', '[10,10][270,60]')
        clipped = node('United States +1', '[20,55][180,75]')
        uruguay = node('Uruguay +598', '[20,100][180,130]')
        vietnam = node('Vietnam +84', '[20,400][180,430]')
        revealed = node('United States +1', '[20,110][180,140]')
        self.state.country_reverse_started = True
        self.state.country_reverse_swipes = 1
        with patch.object(flow, '_country_nodes', return_value=[header, revealed, uruguay]), \
             patch.object(flow, '_scroll_up') as scroll, \
             patch.object(self.stop, 'wait', return_value=False):
            result = flow._find_scrolling(self.phone, 'United States +1', self.deadline,
                                          self.stop, country_list=True,
                                          nodes=[header, clipped, uruguay, vietnam],
                                          country_state=self.state)
        self.assertIs(result, revealed)
        scroll.assert_called_once()
        self.assertTrue(scroll.call_args.kwargs['gentle_reverse'])
        self.assertEqual(self.state.country_reverse_swipes, 2)

    def test_b6_rechecks_header_clearance_before_tap(self):
        header = node('Country/region code', '[10,10][270,60]')
        safe = node('United States +1', '[20,100][180,130]')
        clipped = node('United States +1', '[20,55][180,85]')
        uruguay = node('Uruguay +598', '[20,150][180,180]')
        initial = [header, safe, uruguay]
        changed = [header, clipped, uruguay]
        confirmed = [node('Sign in or create account'), node(flow.PHONE_FIELD), node('US +1')]
        action = next(step.action for step in flow.build_common_steps(
            self.phone, lambda _: None, registration=self.state) if step.name.startswith('b6 '))
        with patch.object(flow, '_country_nodes', side_effect=[initial, changed, initial, confirmed]), \
             patch.object(flow, '_find_scrolling', return_value=safe) as find, \
             patch.object(flow, '_tap_for_transition') as tap, \
             patch.object(self.stop, 'wait', return_value=False):
            action(self.job, self.deadline, self.stop)
        self.assertEqual(find.call_count, 2)
        tap.assert_called_once_with(self.phone, safe, self.deadline)

    def test_relay_device_state_does_not_hide_rejected_shell(self):
        state = SimpleNamespace(returncode=0, stdout='device\n')
        for shell, expected in [('13\n', True), ('Invalid password', False)]:
            with self.subTest(shell=shell), patch.object(flow, 'cloud_adb', side_effect=[
                    state, SimpleNamespace(returncode=0, stdout=shell)]):
                self.assertEqual(flow._morelogin_adb_online(self.phone), expected)

    def test_morelogin_unreadable_screen_stops_instead_of_retrying_forever(self):
        reader = Mock(relay_owner_pid=99)
        for online, attempts in ((False, 3), (True, 6)):
            with self.subTest(online=online), \
                 patch('amazon_android.isolated_reader.current', return_value=reader), \
                 patch.object(flow, '_read_nodes_once', side_effect=flow._UiReadIncomplete('failed')) as read, \
                 patch.object(flow, '_morelogin_adb_online', return_value=online), \
                 patch.object(self.stop, 'wait', return_value=False):
                with self.assertRaises(flow._MoreLoginReadStop):
                    flow._read_nodes(self.phone, self.deadline, self.stop)
                self.assertEqual(read.call_count, attempts)

    def test_unrecognized_browsing_page_survives_visual_fallback(self):
        page = [node('Search in Deals')]
        reader = Mock(relay_owner_pid=99, call=Mock(side_effect=[ToolError('failed'), page]))
        with patch('amazon_android.isolated_reader.current', return_value=reader):
            self.assertEqual(flow._read_nodes_once(self.phone, self.deadline, self.stop), page)

    def test_b7_waits_before_retry_and_never_exceeds_two_taps(self):
        with patch.object(flow, '_registration_nodes', return_value=self.form + [self.button]), \
             patch.object(flow, '_keyboard_visible', return_value=False), \
             patch.object(flow, '_tap_for_transition') as tap, \
             patch.object(self.stop, 'wait', return_value=False), \
             patch.object(flow, '_wait_screen', side_effect=flow._ScreenWaitExpired('timeout')):
            for _ in range(2):
                with self.assertRaises(RecoverableStepError):
                    self.action(self.job, self.deadline, self.stop)
            with self.assertRaises(flow._MoreLoginContinuePending):
                self.action(self.job, self.deadline, self.stop)
        self.assertEqual(tap.call_count, 2)

    def test_b7_does_not_retry_when_amazon_has_advanced(self):
        advanced = [node('Looks like you are new to Amazon'), node('Proceed to create an account')]
        with patch.object(flow, '_registration_nodes', side_effect=[self.form + [self.button], advanced]), \
             patch.object(flow, '_keyboard_visible', return_value=False), \
             patch.object(flow, '_tap_for_transition') as tap, \
             patch.object(flow, '_wait_screen', side_effect=flow._ScreenWaitExpired('timeout')):
            with self.assertRaises(RecoverableStepError):
                self.action(self.job, self.deadline, self.stop)
            self.action(self.job, self.deadline, self.stop)
        tap.assert_called_once()

    def test_b7_pauses_after_five_unresolved_reads_only_for_morelogin(self):
        session = PostMenuSession('batch', 0, 'q1', registration=self.state)
        def unresolved(*_args):
            raise flow._ActionNotResolved('không thấy nút')
        with patch.object(self.stop, 'wait', return_value=False):
            session.run(self.job, (PostMenuStep('b7 Continue', unresolved),), lambda *_: None, self.stop)
        self.assertEqual(session.state, 'PAUSED')
        self.assertIn('5 lần', session.last_error)

    def test_b7_wrong_number_pauses_without_hiding_the_reason(self):
        session = PostMenuSession('batch', 0, 'q1', registration=self.state)
        wrong = self.form[:-1] + [node('2025559999', kind='android.widget.EditText'), self.button]
        with patch.object(flow, '_registration_nodes', return_value=wrong), \
             patch.object(flow, '_tap_for_transition') as tap:
            session.run(self.job, (PostMenuStep('b7 Continue', self.action),), lambda *_: None, self.stop)
        self.assertEqual(session.state, 'PAUSED')
        self.assertIn('không khớp', session.last_error)
        tap.assert_not_called()

    def test_all_twelve_slots_have_identical_app_step_sequences(self):
        for mode, followup in (('create', 'none'), ('login', 'none'),
                               ('login', 'card_only'), ('login', 'address_and_card')):
            for two_fa in (False, True):
                sw = RegistrationState(flow_mode=mode, login_followup=followup, two_fa_enabled=two_fa)
                expected = [step.name for step in build_random_steps(self.phone, lambda _: None, registration=sw)]
                for index in range(12):
                    state = RegistrationState(flow_mode=mode, login_followup=followup,
                                              two_fa_enabled=two_fa, morelogin_country_fallback=True)
                    phone = CloudPhone(f'127.0.0.1:{5001 + index}')
                    actual = [step.name for step in build_random_steps(phone, lambda _: None, registration=state)]
                    self.assertEqual(actual, expected, (mode, followup, two_fa, index))


if __name__ == '__main__':
    unittest.main()
