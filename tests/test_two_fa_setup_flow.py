import base64
import io
import threading
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch
from PIL import Image, ImageDraw

from amazon_android.cloud import CloudPhone
from amazon_android.core import ToolError
from amazon_android.desktop import Window
from amazon_android.post_menu import AttemptDeadline, PostMenuSession, RegistrationState
from amazon_android.runner import AccountData, RunJob
from amazon_android.two_fa import build_two_fa_setup_steps, totp_code
from amazon_android.two_fa_setup_flow import (_checkbox, _clear_expired_totp, _edit_field, _key_from_nodes, _otp_uri_secret, _scroll_to_authenticator, _scroll_to_top,
                                              _type_once, _wait_target)


def node(text, bounds='[30,100][290,125]', **attributes):
    return {'text': text, 'bounds': bounds, 'visible-to-user': 'true', **attributes}


class TwoFASetupFlowTests(unittest.TestCase):
    def test_books_navigation_stops_after_see_all_deals_for_each_phone(self):
        for index in range(12):
            with self.subTest(phone=index + 1):
                phone = CloudPhone(f'127.0.0.1:{5001 + index}')
                state = RegistrationState(flow_mode='create', two_fa_enabled=True)
                job = RunJob(index, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
                actions = []
                def wait_target(_phone, label, _deadline, _stop, **_kwargs):
                    return [node(label)], node(label)
                def tap(_phone, target, _deadline):
                    actions.append(target['text'])
                steps = build_two_fa_setup_steps(phone, state)[13:]
                session = PostMenuSession('batch', index, f'q{index + 1}', registration=state)
                with patch('amazon_android.two_fa_setup_flow._navigation_nodes', return_value=[node('tab')]), \
                     patch('amazon_android.two_fa_setup_flow._account_tab', return_value=node('person')), \
                     patch('amazon_android.two_fa_setup_flow._browse_tab', return_value=node('browse')), \
                     patch('amazon_android.two_fa_setup_flow._wait_target', side_effect=wait_target), \
                     patch('amazon_android.two_fa_setup_flow._foreground'), \
                     patch('amazon_android.two_fa_setup_flow._tap', side_effect=tap):
                    session.run(job, steps, lambda *_: None, threading.Event())
                    self.assertEqual(session.state, 'PAUSED')
                    self.assertEqual(session.next_step, 5)
                    self.assertIn('chờ hướng dẫn chọn sách', session.last_error)
                    session.run(job, steps, lambda *_: None, threading.Event())
                self.assertEqual(actions, ['person', 'browse', 'Shop by Department', 'Books', 'See all deals'])
                self.assertEqual(state.two_fa_setup_done, set(range(14, 19)))

    def test_expanded_departments_are_not_collapsed(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        with patch('amazon_android.two_fa_setup_flow._wait_target',
                   return_value=([node('Shop by Department'), node('Books')], node('Shop by Department'))), \
             patch('amazon_android.two_fa_setup_flow._tap') as tap:
            build_two_fa_setup_steps(phone, state)[15].action(job, AttemptDeadline(30), threading.Event())
        tap.assert_not_called()
        self.assertIn(16, state.two_fa_setup_done)

    def test_stop_and_resume_after_person_does_not_tap_it_twice(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        session = PostMenuSession('batch', 0, 'q1', registration=state)
        steps = build_two_fa_setup_steps(phone, state)[13:]
        stop_after = threading.Event()
        actions = []
        def tap(_phone, target, _deadline):
            actions.append(target['text'])
            if target['text'] == 'person':
                stop_after.set()
        with patch('amazon_android.two_fa_setup_flow._navigation_nodes', return_value=[node('tab')]), \
             patch('amazon_android.two_fa_setup_flow._account_tab', return_value=node('person')), \
             patch('amazon_android.two_fa_setup_flow._browse_tab', return_value=node('browse')), \
             patch('amazon_android.two_fa_setup_flow._wait_target',
                   side_effect=lambda _p, label, _d, _s, **_k: ([node(label)], node(label))), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap', side_effect=tap):
            session.run(job, steps, lambda *_: None, threading.Event(), stop_after_step=stop_after)
            self.assertEqual(session.next_step, 1)
            stop_after.clear()
            session.run(job, steps, lambda *_: None, threading.Event(), stop_after_step=stop_after)
        self.assertEqual(actions, ['person', 'browse', 'Shop by Department', 'Books', 'See all deals'])
        self.assertEqual(session.state, 'PAUSED')

    def test_uncertain_deals_tap_is_not_repeated(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        step = build_two_fa_setup_steps(phone, state)[17]
        with patch('amazon_android.two_fa_setup_flow._wait_target', return_value=([node('See all deals')], node('See all deals'))), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap', side_effect=ToolError('uncertain')) as tap:
            for _ in range(2):
                with self.assertRaises(ToolError):
                    step.action(job, AttemptDeadline(30), threading.Event())
        tap.assert_called_once()
        self.assertNotIn(18, state.two_fa_setup_done)

    def test_authenticator_option_scrolls_down_immediately_when_offscreen(self):
        phone = CloudPhone('127.0.0.1:5001')
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text',
                   side_effect=[[node('Use your mobile number')], [node('Use an authenticator app')]]), \
             patch('amazon_android.two_fa_setup_flow._read') as native, \
             patch('amazon_android.two_fa_setup_flow._scroll_to_authenticator') as scroll:
            _, target = _wait_target(phone, 'Use an authenticator app', AttemptDeadline(30),
                                     stop, scroll=True, fast_scroll=True)
        self.assertEqual(target['text'], 'Use an authenticator app')
        scroll.assert_called_once()
        native.assert_not_called()
        stop.wait.assert_called_once_with(.2)

    def test_authenticator_option_when_visible_does_not_scroll(self):
        phone = CloudPhone('127.0.0.1:5001')
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text',
                   return_value=[node('Use an authenticator app')]), \
             patch('amazon_android.two_fa_setup_flow._scroll_to_authenticator') as scroll:
            _wait_target(phone, 'Use an authenticator app', AttemptDeadline(30),
                         stop, scroll=True, fast_scroll=True)
        scroll.assert_not_called()

    def test_authenticator_search_does_not_scroll_old_get_started_page(self):
        phone = CloudPhone('127.0.0.1:5001')
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text',
                   side_effect=[[node('Get Started')], [node('Use your mobile number')],
                                [node('Use an authenticator app')]]), \
             patch('amazon_android.two_fa_setup_flow._scroll_to_authenticator') as scroll:
            _wait_target(phone, 'Use an authenticator app', AttemptDeadline(30),
                         stop, scroll=True, fast_scroll=True)
        scroll.assert_called_once()

    def test_authenticator_scroll_swipes_finger_up(self):
        phone = CloudPhone('127.0.0.1:5001')
        with patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._size', return_value=(400, 800)), \
             patch('amazon_android.two_fa_setup_flow.cloud_adb') as adb:
            _scroll_to_authenticator(phone, AttemptDeadline(30))
        args = adb.call_args.args
        self.assertGreater(int(args[5]), int(args[7]))
        self.assertEqual(args[8], '550')

    def test_authenticator_step_uses_fast_downward_search(self):
        state = RegistrationState(flow_mode='create', two_fa_enabled=True)
        phone = CloudPhone('127.0.0.1:5001')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        step = build_two_fa_setup_steps(phone, state)[8]
        with patch('amazon_android.two_fa_setup_flow._wait_target',
                   return_value=([node('Use an authenticator app')],
                                 node('Use an authenticator app'))) as wait, \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition') as tap:
            step.action(job, AttemptDeadline(30), threading.Event())
        self.assertEqual(wait.call_args.kwargs, {'scroll': True, 'fast_scroll': True})
        tap.assert_called_once()

    def test_totp_qr_accepts_only_supported_parameters(self):
        self.assertEqual(_otp_uri_secret('otpauth://totp/example?secret=JBSWY3DPEHPK3PXP'),
                         'JBSWY3DPEHPK3PXP')
        for value in ('https://example.com/?secret=JBSWY3DPEHPK3PXP',
                      'otpauth://hotp/example?secret=JBSWY3DPEHPK3PXP',
                      'otpauth://totp/example?secret=JBSWY3DPEHPK3PXP&digits=8',
                      'otpauth://totp/example?secret=JBSWY3DPEHPK3PXP&period=60'):
            self.assertEqual(_otp_uri_secret(value), '')

    def test_return_to_top_swipes_finger_down(self):
        phone = CloudPhone('127.0.0.1:5001')
        with patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._size', return_value=(400, 800)), \
             patch('amazon_android.two_fa_setup_flow.cloud_adb') as adb:
            _scroll_to_top(phone, AttemptDeadline(30))
        args = adb.call_args.args
        self.assertLess(int(args[5]), int(args[7]))

    def test_account_is_read_without_scrolling_down_and_can_return_toward_top(self):
        phone = CloudPhone('127.0.0.1:5001')
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text',
                   side_effect=[[node('other')], [node('other')], [node('other')], [node('Account')]]), \
             patch('amazon_android.two_fa_setup_flow._read', return_value=[]), \
             patch('amazon_android.two_fa_setup_flow._scroll') as scroll_down, \
             patch('amazon_android.two_fa_setup_flow._scroll_to_top') as scroll_top:
            _, target = _wait_target(phone, 'Account', AttemptDeadline(30), stop,
                                     return_to_top=True)
        self.assertEqual(target['text'], 'Account')
        scroll_down.assert_not_called()
        scroll_top.assert_called_once()

    def test_target_uses_native_text_when_ocr_cannot_read_it(self):
        phone = CloudPhone('127.0.0.1:5001')
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text', return_value=[node('other')]), \
             patch('amazon_android.two_fa_setup_flow._read', return_value=[node('Login & security')]), \
             patch('amazon_android.two_fa_setup_flow._scroll') as scroll:
            _, target = _wait_target(phone, 'Login & security', AttemptDeadline(30), stop, scroll=True)
        self.assertEqual(target['text'], 'Login & security')
        scroll.assert_not_called()

    def test_blank_loading_frames_are_read_again_without_swiping(self):
        phone = CloudPhone('127.0.0.1:5001')
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text',
                   side_effect=[[], [], [], [node('Account')]]), \
             patch('amazon_android.two_fa_setup_flow._read', return_value=[]), \
             patch('amazon_android.two_fa_setup_flow._scroll_to_top') as scroll:
            _, target = _wait_target(phone, 'Account', AttemptDeadline(30), stop,
                                     return_to_top=True)
        self.assertEqual(target['text'], 'Account')
        scroll.assert_not_called()

    def test_both_readers_transient_failure_is_retried_without_swiping(self):
        phone = CloudPhone('127.0.0.1:5001')
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text',
                   side_effect=[ToolError('temporary'), [node('Account')]]), \
             patch('amazon_android.two_fa_setup_flow._read', side_effect=ToolError('temporary')), \
             patch('amazon_android.two_fa_setup_flow._scroll') as scroll:
            _, target = _wait_target(phone, 'Account', AttemptDeadline(30), stop)
        self.assertEqual(target['text'], 'Account')
        scroll.assert_not_called()

    def test_account_step_never_requests_downward_scroll(self):
        state = RegistrationState(flow_mode='create', two_fa_enabled=True)
        phone = CloudPhone('127.0.0.1:5001')
        step = build_two_fa_setup_steps(phone, state)[1]
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        with patch('amazon_android.two_fa_setup_flow._wait_target',
                   return_value=([node('Account')], node('Account'))) as wait, \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition'):
            step.action(job, AttemptDeadline(30), threading.Event())
        self.assertEqual([call.kwargs for call in wait.call_args_list],
                         [{'scroll': False, 'return_to_top': True}, {'return_to_top': True}])

    def test_orders_page_recovers_via_person_then_account_before_login_security(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create', two_fa_enabled=True)
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        step = build_two_fa_setup_steps(phone, state)[2]
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        reads = [[node('Purchase history')], [node('Account')], [node('Login & security')],
                 [node('Login & security')]]
        with patch('amazon_android.two_fa_setup_flow._read_text', side_effect=reads), \
             patch('amazon_android.two_fa_setup_flow._read', return_value=[]), \
             patch('amazon_android.two_fa_setup_flow._account_tab', return_value=node('person')), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._scroll') as scroll, \
             patch('amazon_android.two_fa_setup_flow._wait_security_destination'), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition') as tap, \
             patch('amazon_android.two_fa_setup_flow._tap', side_effect=lambda *a: tap(*a)):
            step.action(job, AttemptDeadline(30), stop)
        self.assertEqual([call.args[1]['text'] for call in tap.call_args_list],
                         ['person', 'Account', 'Login & security'])
        scroll.assert_not_called()

    def test_stop_during_orders_recovery_does_not_tap_person_twice(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create', two_fa_enabled=True)
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        step = build_two_fa_setup_steps(phone, state)[2]
        stop = threading.Event()
        calls = []
        def tap(_phone, target, _deadline):
            calls.append(target['text'])
            if target['text'] == 'person':
                stop.set()
        with patch('amazon_android.two_fa_setup_flow._read_text',
                   side_effect=[[node('Purchase history')], [node('Purchase history')],
                                [node('Account')], [node('Login & security')],
                                [node('Login & security')]]), \
             patch('amazon_android.two_fa_setup_flow._read', return_value=[]), \
             patch('amazon_android.two_fa_setup_flow._account_tab', return_value=node('person')), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._wait_security_destination'), \
             patch('amazon_android.two_fa_setup_flow._tap', side_effect=tap), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition', side_effect=tap):
            with self.assertRaises(ToolError):
                step.action(job, AttemptDeadline(30), stop)
            stop.clear()
            step.action(job, AttemptDeadline(30), stop)
        self.assertEqual(calls, ['person', 'Account', 'Login & security'])

    def test_resume_after_orders_recovery_can_find_account_on_person_page(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create', two_fa_enabled=True,
                                  two_fa_orders_recovery='person_sent')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        step = build_two_fa_setup_steps(phone, state)[2]
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text',
                   side_effect=[[node('Account')], [node('Account')], [node('Login & security')],
                                [node('Login & security')]]), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._scroll') as scroll, \
             patch('amazon_android.two_fa_setup_flow._wait_security_destination'), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition') as tap, \
             patch('amazon_android.two_fa_setup_flow._tap', side_effect=lambda *a: tap(*a)):
            step.action(job, AttemptDeadline(30), stop)
        self.assertEqual([call.args[1]['text'] for call in tap.call_args_list],
                         ['Account', 'Login & security'])
        scroll.assert_not_called()

    def test_security_sms_uses_fresh_code_for_each_machine_and_submits_once(self):
        for index in range(12):
            with self.subTest(phone=index + 1):
                phone = CloudPhone(f'127.0.0.1:{5001 + index}')
                state = RegistrationState(flow_mode='create', two_fa_enabled=True,
                                          code='123456', two_fa_security_sms_requested_at=1.0)
                account = AccountData('1', 'x', 'pw', f'https://example.com/{index}')
                job = RunJob(index, 'batch', None, account=account)
                step = build_two_fa_setup_steps(phone, state)[3]
                sms = [node('Enter verification code'), node('Submit code', '[40,180][300,220]')]
                password = [node('Password', '[20,100][110,120]'),
                            node('Create', '[220,100][300,120]')]
                field = node('', '[40,130][300,165]', **{'class': 'android.widget.EditText',
                                                           'focused': 'true'})
                stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
                with patch('amazon_android.two_fa_setup_flow._read_text',
                           side_effect=[sms, sms, password, password]), \
                     patch('amazon_android.two_fa_setup_flow.wait_for_new_otp', return_value='654321') as get_code, \
                     patch('amazon_android.two_fa_setup_flow._edit_field', return_value=field), \
                     patch('amazon_android.two_fa_setup_flow.cloud_screenshot', return_value=b''), \
                     patch('amazon_android.two_fa_setup_flow._qr_key_from_image', return_value=''), \
                     patch('amazon_android.two_fa_setup_flow._keyboard_visible', return_value=False), \
                     patch('amazon_android.two_fa_setup_flow._wait_target', return_value=(sms, sms[1])), \
                     patch('amazon_android.two_fa_setup_flow._wait_password_destination'), \
                     patch('amazon_android.two_fa_setup_flow._foreground'), \
                     patch('amazon_android.two_fa_setup_flow.type_characters') as typing, \
                     patch('amazon_android.two_fa_setup_flow._tap') as submit, \
                     patch('amazon_android.two_fa_setup_flow._tap_for_transition'):
                    step.action(job, AttemptDeadline(30), stop)
                get_code.assert_called_once()
                self.assertEqual(get_code.call_args.args, (account.otp_url, '123456'))
                self.assertEqual(get_code.call_args.kwargs['not_before'], 5.0)
                typing.assert_called_once()
                self.assertEqual(typing.call_args.args[1], '654321')
                self.assertEqual(submit.call_count, 2)
                self.assertEqual(submit.call_args_list[0].args[1], sms[1])
                self.assertEqual(submit.call_args_list[1].args[1]['text'], 'Create')
                self.assertTrue(state.two_fa_security_sms_submit_sent)
                self.assertIn(4, state.two_fa_setup_done)

    def test_interrupted_sms_input_can_resume_if_native_field_contains_same_code(self):
        state = RegistrationState(two_fa_security_sms_sent=True,
                                  two_fa_security_sms_code='654321')
        field = node('654321', **{'class': 'android.widget.EditText', 'focused': 'true'})
        with patch('amazon_android.two_fa_setup_flow._edit_field', return_value=field), \
             patch('amazon_android.two_fa_setup_flow.type_characters') as typing:
            _type_once(CloudPhone('127.0.0.1:5001'), AttemptDeadline(30),
                       threading.Event(), state, 'security_sms', '654321')
        typing.assert_not_called()
        self.assertTrue(state.two_fa_security_sms_input_done)

    def test_expired_totp_is_replaced_only_after_native_readback_matches(self):
        key = 'JBSWY3DPEHPK3PXP'
        state = RegistrationState(two_fa_secret=key, two_fa_otp_sent=True,
                                  two_fa_otp_input_done=True, two_fa_otp_period=30)
        old = totp_code(key, timestamp=900)
        value = node(old, **{'class': 'android.widget.EditText', 'focused': 'true'})
        blank = node('', **{'class': 'android.widget.EditText', 'focused': 'true'})
        phone = CloudPhone('127.0.0.1:5001')
        with patch('amazon_android.two_fa_setup_flow._edit_field', side_effect=[value, value, blank]), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition'), \
             patch('amazon_android.two_fa_setup_flow._clear_name_input') as clear:
            _clear_expired_totp(phone, state, AttemptDeadline(30), threading.Event())
        clear.assert_called_once()
        self.assertFalse(state.two_fa_otp_sent)
        self.assertIsNone(state.two_fa_otp_period)

    def test_expired_totp_with_unreadable_old_value_is_never_cleared(self):
        state = RegistrationState(two_fa_secret='JBSWY3DPEHPK3PXP',
                                  two_fa_otp_sent=True, two_fa_otp_period=30)
        field = node('', vision='true', **{'class': 'android.widget.EditText'})
        with patch('amazon_android.two_fa_setup_flow._edit_field', return_value=field), \
             patch('amazon_android.two_fa_setup_flow._clear_name_input') as clear:
            with self.assertRaises(ToolError):
                _clear_expired_totp(CloudPhone('127.0.0.1:5001'), state,
                                    AttemptDeadline(30), threading.Event())
        clear.assert_not_called()

    def test_security_sms_ocr_finds_unlabelled_input_above_submit_button(self):
        image = Image.new('RGB', (370, 750), 'white')
        draw = ImageDraw.Draw(image)
        draw.rounded_rectangle((36, 175, 340, 220), radius=8, outline='#888888', width=2)
        heading = node('Enter verification code', '[40,75][205,95]')
        button = node('Submit code', '[140,278][240,296]')
        buffer = io.BytesIO()
        image.save(buffer, format='PNG')
        with patch('amazon_android.two_fa_setup_flow._read_hierarchy', return_value=[]), \
             patch('amazon_android.two_fa_setup_flow._read', side_effect=ToolError('visual unavailable')), \
             patch('amazon_android.two_fa_setup_flow.cloud_screenshot', return_value=buffer.getvalue()), \
             patch('amazon_android.vision.ocr_nodes', return_value=[heading, button]):
            result = _edit_field(CloudPhone('127.0.0.1:5001'), AttemptDeadline(30),
                                 threading.Event(), 'security_sms')
        self.assertEqual(result['class'], 'android.widget.EditText')

    def test_two_fa_key_parser_joins_lines_and_rejects_ambiguous_values(self):
        key = base64.b32encode(b'example-secret-12345').decode().rstrip('=')
        nodes = [node(' '.join(key[i:i+4] for i in range(0, 16, 4)), '[30,100][260,115]'),
                 node(' '.join(key[i:i+4] for i in range(16, len(key), 4)), '[30,116][260,131]')]
        self.assertEqual(_key_from_nodes(nodes), key)
        another = base64.b32encode(b'another-example-key!').decode().rstrip('=')
        nodes.append(node(' '.join(another[i:i+4] for i in range(0, len(another), 4)),
                          '[30,200][260,215]'))
        with self.assertRaises(ToolError):
            _key_from_nodes(nodes)

    def test_qr_key_is_used_when_text_cannot_be_read(self):
        secret = 'JBSWY3DPEHPK3PXP'
        state = RegistrationState(flow_mode='create', two_fa_qr_secret=secret)
        phone = CloudPhone('127.0.0.1:5001')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        step = build_two_fa_setup_steps(phone, state)[10]
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text', return_value=[]), \
             patch('amazon_android.two_fa_setup_flow._type_once') as typing, \
             patch('amazon_android.two_fa_setup_flow._dismiss_keyboard'), \
             patch('amazon_android.two_fa_setup_flow._wait_target', return_value=([], node('Verify OTP and continue'))), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition'), \
             patch('amazon_android.two_fa_setup_flow.time.time', return_value=900):
            step.action(job, AttemptDeadline(30), stop)
        self.assertEqual(state.two_fa_secret, secret)
        self.assertEqual(typing.call_args.args[-1], totp_code(secret, timestamp=900))

    def test_matching_qr_and_text_key_skips_second_ocr_read(self):
        secret = 'JBSWY3DPEHPK3PXP'
        state = RegistrationState(flow_mode='create', two_fa_qr_secret=secret)
        phone = CloudPhone('127.0.0.1:5001')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        step = build_two_fa_setup_steps(phone, state)[10]
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text',
                   return_value=[node('JBSW Y3DP EHPK 3PXP')]) as read, \
             patch('amazon_android.two_fa_setup_flow._type_once') as typing, \
             patch('amazon_android.two_fa_setup_flow._dismiss_keyboard'), \
             patch('amazon_android.two_fa_setup_flow._wait_target', return_value=([], node('Verify OTP and continue'))), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition'), \
             patch('amazon_android.two_fa_setup_flow.time.time', return_value=900):
            step.action(job, AttemptDeadline(30), stop)
        read.assert_called_once()
        self.assertEqual(state.two_fa_secret, secret)
        self.assertEqual(typing.call_args.args[-1], totp_code(secret, timestamp=900))

    def test_qr_and_text_disagreement_stops_before_entering_a_code(self):
        state = RegistrationState(flow_mode='create', two_fa_qr_secret='JBSWY3DPEHPK3PXP')
        phone = CloudPhone('127.0.0.1:5001')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        step = build_two_fa_setup_steps(phone, state)[10]
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._read_text',
                   return_value=[node('GEZD GNBV GY3T QOJQ')]), \
             patch('amazon_android.two_fa_setup_flow._type_once') as typing:
            with self.assertRaises(ToolError):
                step.action(job, AttemptDeadline(30), stop)
        typing.assert_not_called()

    def test_all_phones_use_row_password_and_their_own_key_through_final_button(self):
        for index in range(12):
            with self.subTest(phone=index + 1):
                phone = CloudPhone(f'127.0.0.1:{5001 + index}')
                state = RegistrationState(flow_mode='create', two_fa_enabled=True)
                key = base64.b32encode(f'secret-number-{index:02d}'.encode()).decode().rstrip('=')
                key_nodes = [node(' '.join(key[i:i+4] for i in range(0, len(key), 4)))]
                account = AccountData('1', 'Example', f'pw-{index}', '', two_fa='')
                job = RunJob(index, 'batch', None, account=account)
                actions = []
                field = node('', '[40,220][300,260]', **{'class': 'android.widget.EditText',
                                                            'focused': 'true'})
                def wait_target(_phone, label, _deadline, _stop, **_kwargs):
                    return [node(label)], node(label)
                def tap(_phone, target, _deadline):
                    actions.append(('tap', target.get('text', 'icon')))
                def entered(_phone, value, _deadline, _stop):
                    actions.append(('input', value))
                with patch('amazon_android.two_fa_setup_flow._read', return_value=[]), \
                     patch('amazon_android.two_fa_setup_flow._account_tab', return_value=node('person')), \
                     patch('amazon_android.two_fa_setup_flow._navigation_nodes', return_value=[node('tab')]), \
                     patch('amazon_android.two_fa_setup_flow._browse_tab', return_value=node('browse')), \
                     patch('amazon_android.two_fa_setup_flow._wait_target', side_effect=wait_target), \
                     patch('amazon_android.two_fa_setup_flow._wait_login_security',
                           return_value=([], node('Login & security'))), \
                     patch('amazon_android.two_fa_setup_flow._wait_password_destination'), \
                     patch('amazon_android.two_fa_setup_flow._read_text', return_value=key_nodes), \
                     patch('amazon_android.two_fa_setup_flow._password_action', return_value=node('Create')), \
                     patch('amazon_android.two_fa_setup_flow._edit_field', return_value=field), \
                     patch('amazon_android.two_fa_setup_flow._foreground'), \
                     patch('amazon_android.two_fa_setup_flow._tap', side_effect=tap), \
                     patch('amazon_android.two_fa_setup_flow._tap_for_transition', side_effect=tap), \
                     patch('amazon_android.two_fa_setup_flow._keyboard_visible', return_value=False), \
                     patch('amazon_android.two_fa_setup_flow.type_characters', side_effect=entered), \
                     patch('amazon_android.two_fa_setup_flow._type_totp_digits', side_effect=entered), \
                     patch('amazon_android.two_fa_setup_flow._checkbox', return_value=(node('box'), False)), \
                     patch('amazon_android.two_fa_setup_flow.time.time', return_value=900):
                    session = PostMenuSession('batch', index, f'q{index+1}', registration=state)
                    session.run(job, build_two_fa_setup_steps(phone, state)[:15],
                                lambda *_: None, threading.Event())
                self.assertEqual(session.state, 'DONE')
                self.assertEqual(state.two_fa_secret, key)
                self.assertEqual([value for kind, value in actions if kind == 'input'],
                                 [account.password, totp_code(key, timestamp=900)])
                self.assertEqual(actions[-3:], [('tap', 'Got it. Turn on Two-Step Verification'),
                                                ('tap', 'person'), ('tap', 'browse')])
                self.assertEqual(state.two_fa_setup_done, set(range(1, 16)))

    def test_uncertain_password_entry_is_not_retyped_on_resume(self):
        state = RegistrationState()
        field = node('', **{'class': 'android.widget.EditText', 'focused': 'true'})
        with patch('amazon_android.two_fa_setup_flow._edit_field', return_value=field), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition'), \
             patch('amazon_android.two_fa_setup_flow.type_characters',
                   side_effect=ToolError('input interrupted')) as typing:
            for _ in range(2):
                with self.assertRaises(ToolError):
                    _type_once(CloudPhone('127.0.0.1:5001'), AttemptDeadline(30),
                               threading.Event(), state, 'password', 'example-password')
            typing.assert_called_once()

    def test_totp_digits_use_one_adb_session_and_separate_key_events(self):
        from amazon_android.two_fa_setup_flow import _type_totp_digits
        phone = CloudPhone('127.0.0.1:5001')
        with patch('amazon_android.two_fa_setup_flow.cloud_adb',
                   return_value=SimpleNamespace(returncode=0)) as adb:
            _type_totp_digits(phone, '012345', AttemptDeadline(30), threading.Event())
        adb.assert_called_once()
        self.assertEqual(adb.call_args.args, (phone, 'shell'))
        self.assertEqual(adb.call_args.kwargs['input_text'],
                         ''.join(f'input text {digit} || exit 1\n' for digit in '012345'))

    def test_totp_partial_input_is_not_retyped_after_adb_failure(self):
        state = RegistrationState()
        field = node('', **{'class': 'android.widget.EditText', 'focused': 'true'})
        with patch('amazon_android.two_fa_setup_flow._edit_field', return_value=field), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition'), \
             patch('amazon_android.two_fa_setup_flow.cloud_adb',
                   return_value=SimpleNamespace(returncode=1)) as adb:
            for _ in range(2):
                with self.assertRaises(ToolError):
                    _type_once(CloudPhone('127.0.0.1:5001'), AttemptDeadline(30),
                               threading.Event(), state, 'otp', '012345')
        adb.assert_called_once()
        self.assertTrue(state.two_fa_otp_sent)
        self.assertFalse(state.two_fa_otp_input_done)

    def test_totp_with_fourteen_seconds_remaining_does_not_wait_for_new_period(self):
        state = RegistrationState(flow_mode='create', two_fa_secret='JBSWY3DPEHPK3PXP')
        phone = CloudPhone('127.0.0.1:5001')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'Example', 'pw', ''))
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch('amazon_android.two_fa_setup_flow._type_once') as typing, \
             patch('amazon_android.two_fa_setup_flow._dismiss_keyboard'), \
             patch('amazon_android.two_fa_setup_flow._wait_target', return_value=([], node('Verify OTP and continue'))), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap_for_transition'), \
             patch('amazon_android.two_fa_setup_flow.time.time', return_value=916):
            build_two_fa_setup_steps(phone, state)[10].action(job, AttemptDeadline(30), stop)
        stop.wait.assert_not_called()
        self.assertEqual(typing.call_args.args[-1], totp_code(state.two_fa_secret, timestamp=916))

    def test_visual_password_fallback_does_not_type_over_filled_box(self):
        image = Image.new('RGB', (360, 640), 'white')
        draw = ImageDraw.Draw(image)
        draw.rounded_rectangle((12, 140, 348, 182), radius=9, outline='#999999')
        label = node('Password (at least 6 characters)', '[30,110][230,124]')
        phone = CloudPhone('127.0.0.1:5001')
        def render():
            buffer = io.BytesIO()
            image.save(buffer, format='PNG')
            return buffer.getvalue()
        with patch('amazon_android.two_fa_setup_flow._read_hierarchy', return_value=[]), \
             patch('amazon_android.two_fa_setup_flow._read', return_value=[]), \
             patch('amazon_android.two_fa_setup_flow.cloud_screenshot', side_effect=lambda *_a, **_k: render()), \
             patch('amazon_android.vision.ocr_nodes', return_value=[label]):
            result = _edit_field(phone, AttemptDeadline(30), threading.Event(), 'password')
            self.assertEqual(result['class'], 'android.widget.EditText')
            draw.text((30, 151), 'EXAMPLE', fill='black')
            with self.assertRaises(ToolError):
                _edit_field(phone, AttemptDeadline(30), threading.Event(), 'password')

    def test_checkbox_click_goes_to_final_button_without_waiting_for_stale_readback(self):
        state = RegistrationState(flow_mode='create', two_fa_enabled=True)
        phone = CloudPhone('127.0.0.1:5001')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        steps = build_two_fa_setup_steps(phone, state)
        with patch('amazon_android.two_fa_setup_flow._wait_target', return_value=([], node('label'))), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._checkbox', return_value=(node('box'), False)) as checkbox, \
             patch('amazon_android.two_fa_setup_flow._tap') as tap:
            steps[11].action(job, AttemptDeadline(30), threading.Event())
            steps[12].action(job, AttemptDeadline(30), threading.Event())
            checkbox.assert_called_once()
            self.assertEqual(tap.call_count, 2)
        self.assertTrue({12, 13} <= state.two_fa_setup_done)

    def test_checked_pixels_override_stale_native_unchecked_state(self):
        label = node("Don't require OTP on this browser", '[56,375][293,393]')
        native = node('', '[30,372][52,394]', **{'class': 'android.widget.CheckBox', 'checked': 'false'})
        image = Image.new('RGB', (370, 600), 'white')
        draw = ImageDraw.Draw(image)
        draw.rectangle((30, 372, 51, 393), fill='#2865a4')
        draw.line((35, 382, 39, 386, 47, 376), fill='white', width=2)
        buffer = io.BytesIO()
        image.save(buffer, format='PNG')
        with patch('amazon_android.two_fa_setup_flow._read_hierarchy', return_value=[native]), \
             patch('amazon_android.two_fa_setup_flow.cloud_screenshot', return_value=buffer.getvalue()):
            _, checked = _checkbox(CloudPhone('127.0.0.1:5001'), [label],
                                   AttemptDeadline(30), threading.Event())
        self.assertTrue(checked)

    def test_already_checked_is_not_clicked_again_on_resume(self):
        state = RegistrationState(flow_mode='create', two_fa_enabled=True)
        state.two_fa_setup_sent.add(12)
        phone = CloudPhone('127.0.0.1:5001')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        steps = build_two_fa_setup_steps(phone, state)
        with patch('amazon_android.two_fa_setup_flow._wait_target', return_value=([], node('label'))), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._checkbox', return_value=(node('box'), True)), \
             patch('amazon_android.two_fa_setup_flow._tap') as tap:
            steps[11].action(job, AttemptDeadline(30), threading.Event())
            steps[12].action(job, AttemptDeadline(30), threading.Event())
            tap.assert_called_once()
        self.assertTrue({12, 13} <= state.two_fa_setup_done)

    def test_uncertain_checkbox_tap_resumes_when_screen_shows_checked(self):
        state = RegistrationState(flow_mode='create', two_fa_enabled=True)
        phone = CloudPhone('127.0.0.1:5001')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        steps = build_two_fa_setup_steps(phone, state)
        with patch('amazon_android.two_fa_setup_flow._wait_target', return_value=([], node('label'))), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._checkbox',
                   side_effect=[(node('box'), False), (node('box'), True)]), \
             patch('amazon_android.two_fa_setup_flow._tap',
                   side_effect=[ToolError('uncertain'), None]) as tap:
            with self.assertRaises(ToolError):
                steps[11].action(job, AttemptDeadline(30), threading.Event())
            steps[11].action(job, AttemptDeadline(30), threading.Event())
            steps[12].action(job, AttemptDeadline(30), threading.Event())
        self.assertEqual(tap.call_count, 2)
        self.assertTrue({12, 13} <= state.two_fa_setup_done)

    def test_uncertain_final_tap_is_not_repeated(self):
        state = RegistrationState(flow_mode='create', two_fa_enabled=True)
        phone = CloudPhone('127.0.0.1:5001')
        job = RunJob(0, 'batch', None, account=AccountData('1', 'x', 'pw', ''))
        step = build_two_fa_setup_steps(phone, state)[12]
        with patch('amazon_android.two_fa_setup_flow._wait_target', return_value=([], node('button'))), \
             patch('amazon_android.two_fa_setup_flow._foreground'), \
             patch('amazon_android.two_fa_setup_flow._tap', side_effect=ToolError('uncertain')) as tap:
            for _ in range(2):
                with self.assertRaises(ToolError):
                    step.action(job, AttemptDeadline(30), threading.Event())
            tap.assert_called_once()
        self.assertNotIn(13, state.two_fa_setup_done)

    def test_key_is_published_and_copied_from_the_correct_machine_only(self):
        window = Window.__new__(Window)
        key = 'JBSWY3DPEHPK3PXP'
        state = RegistrationState(two_fa_secret=key)
        window.draft = SimpleNamespace(batch_id='batch')
        window.post_menu_sessions = {1: PostMenuSession('batch', 1, 'q2', registration=state),
                                     2: PostMenuSession('old', 2, 'q3',
                                                        registration=RegistrationState(two_fa_secret='OLD'))}
        window.jobs = {i: RunJob(i, 'batch', None, account=AccountData('1', 'x', '', ''))
                       for i in (1, 2)}
        window.values = [{'two_fa': Mock()} for _ in range(3)]
        window._sync_two_fa_secrets()
        window.values[1]['two_fa'].set.assert_called_once_with(key)
        window.values[2]['two_fa'].set.assert_not_called()
        self.assertEqual(window.jobs[1].account.two_fa, key)
        self.assertTrue(state.two_fa_secret_published)
        window.selected = 1
        window.values[1]['two_fa'].get.return_value = key
        window.root = Mock()
        window._copy_two_fa()
        window.root.clipboard_append.assert_called_once_with(key)
