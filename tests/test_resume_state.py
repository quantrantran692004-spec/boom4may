from worker_helpers import on_worker
from contextlib import nullcontext
from io import BytesIO
import queue
import sys
import threading
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch
from PIL import Image, ImageDraw

from amazon_android.cloud import CloudPhone
from amazon_android.desktop import Window
from amazon_android.post_menu import AttemptDeadline, PostMenuSession, PostMenuStep, RegistrationState
from amazon_android.q1_flow import build_q1_steps
from amazon_android.q2_flow import build_q2_steps
from amazon_android.runner import AccountData, RunJob
from amazon_android.settings import AppSettings, CHANGE_US_FROM_START
from amazon_android.random_prefix import build_random_steps
from amazon_android.account_flow import resume_common_index


class ResumeRegistrationStateTests(unittest.TestCase):
    def setUp(self):
        marketplace = patch('amazon_android.random_prefix.build_marketplace_steps', return_value=())
        marketplace.start()
        self.addCleanup(marketplace.stop)
        addresses = patch('amazon_android.random_prefix.build_create_address_steps', return_value=())
        addresses.start()
        self.addCleanup(addresses.stop)
        address_detail = patch('amazon_android.random_prefix.build_create_address_detail_steps',
                               return_value=())
        address_detail.start()
        self.addCleanup(address_detail.stop)
        self.job = RunJob(0, "batch", None, account=AccountData(
            "12025550123", "Example User", "Example456!",
            "https://apifc.net/smsrecord?token=q1"))
        self.window = Window.__new__(Window)
        self.window.cancel = threading.Event()
        self.window.events = queue.Queue()
        self.window.otp_events = queue.Queue()
        self.window.otp_status_events = queue.Queue()
        self.window.jobs = {0: self.job}
        self.window.phone_serials = {0: "127.0.0.1:5001"}
        self.window.post_menu_sessions = {}
        self.window.post_menu_steps = {}
        self.window.post_menu_workers = {}
        self.window.post_menu_stops = {}
        self.window.phone_stop_after_step = {}
        self.window.post_menu_resume_after_stop = set()
        self.window.menu_opened_at = {}
        self.window.values = [{"profile_name": SimpleNamespace(get=lambda: "q1")}]
        self.window.settings = AppSettings(account_flow_mode="login")

    def test_sessions_keep_independent_registration_markers_and_hide_code_in_repr(self):
        first = PostMenuSession("batch", 0, "q1")
        second = PostMenuSession("batch", 1, "q2")
        first.registration.code = "999999"
        first.registration.create_pressed = True
        self.assertIsNot(first.registration, second.registration)
        self.assertEqual(second.registration.code, "")
        self.assertFalse(second.registration.create_pressed)
        self.assertNotIn("999999", repr(first.registration))
        self.assertNotIn("999999", repr(first))

    def test_both_factories_forward_the_supplied_state_to_common_steps(self):
        registration = RegistrationState(123.0, "999999", True)
        phone = CloudPhone("127.0.0.1:5001")
        otp, status = Mock(), Mock()
        for module, factory in (("q1_flow", build_q1_steps),
                                ("q2_flow", build_q2_steps)):
            with self.subTest(module=module), patch(
                    f"amazon_android.{module}.build_common_steps",
                    return_value=()) as common:
                factory(phone, otp, status, registration)
                common.assert_called_once_with(phone, otp, status, registration)

    def test_first_start_creates_state_before_building_steps(self):
        seen = []
        steps = (PostMenuStep("b4", Mock()),)

        def factory(phone, otp, status, registration):
            self.assertIs(self.window.post_menu_sessions[0].registration, registration)
            seen.append((phone.serial, registration))
            return steps

        self.window.post_menu_step_factories = {0: factory}
        with patch("amazon_android.desktop.threading.Thread") as worker:
            self.window._start_post_menu(0)
        session = self.window.post_menu_sessions[0]
        self.assertEqual(session.bound_serial, "127.0.0.1:5001")
        self.assertEqual(session.registration.flow_mode, "login")
        self.assertEqual(seen, [(session.bound_serial, session.registration)])
        self.assertIs(worker.call_args.kwargs["args"][2], steps)
        worker.return_value.start.assert_called_once()

    def test_login_followup_is_captured_when_phone_first_starts(self):
        self.window.settings = AppSettings(account_flow_mode='login',
                                           login_followup='card_only')
        self.window.post_menu_step_factories = {
            0: Mock(return_value=(PostMenuStep('b4', Mock()),))}
        with patch('amazon_android.desktop.threading.Thread'):
            self.window._start_post_menu(0)
        session = self.window.post_menu_sessions[0]
        self.assertEqual(session.registration.flow_mode, 'login')
        self.assertEqual(session.registration.login_followup, 'card_only')
        self.window.settings = AppSettings(account_flow_mode='create')
        self.assertEqual(session.registration.login_followup, 'card_only')

    def test_queued_resume_clears_phone_stop_only_when_worker_restarts(self):
        session = PostMenuSession("batch", 0, "q1", state="PAUSED")
        self.window.post_menu_sessions[0] = session
        self.window.post_menu_step_factories = {0: Mock(return_value=(PostMenuStep("b4", Mock()),))}
        event = threading.Event(); event.set()
        self.window.phone_stop_after_step[0] = event
        self.window.post_menu_resume_after_stop.add(0)
        with patch("amazon_android.desktop.threading.Thread") as worker:
            self.window._start_post_menu(0)
        self.assertFalse(event.is_set())
        self.assertEqual(self.window.post_menu_resume_after_stop, set())
        worker.return_value.start.assert_called_once()

    def test_unguided_q5_reports_missing_prefix_instead_of_silently_returning(self):
        self.window.post_menu_step_factories = {}
        self.window._start_post_menu(4)
        slot, message, state, name = self.window.events.get_nowait()
        self.assertEqual((slot, state, name), (4, 'menu_only', 'q5'))
        self.assertIn('b1–b3', message)
        self.assertEqual(self.window.post_menu_workers, {})

    def test_start_rebinds_changed_serial_without_losing_sent_markers(self):
        session = PostMenuSession("batch", 0, "q1", state="PAUSED",
                                  bound_serial="127.0.0.1:5000")
        session.registration.sms_requested_at = 123.0
        session.registration.code = "999999"
        session.registration.create_pressed = True
        session.registration.tail_choices[12] = "pets"
        session.registration.tail_attempted.add("pets")
        session.registration.tail_completed.add(12)
        self.window.post_menu_sessions[0] = session
        self.window.post_menu_steps[0] = (PostMenuStep("old", Mock()),)
        replacement = (PostMenuStep("new", Mock()),)
        factory = Mock(return_value=replacement)
        self.window.post_menu_step_factories = {0: factory}
        with patch("amazon_android.desktop.threading.Thread") as worker:
            self.window._start_post_menu(0)
        self.assertEqual(factory.call_args.args[0].serial, "127.0.0.1:5001")
        self.assertIs(factory.call_args.args[3], session.registration)
        self.assertIs(worker.call_args.kwargs["args"][2], replacement)
        self.assertEqual((session.registration.sms_requested_at,
                          session.registration.code, session.registration.create_pressed),
                         (123.0, "999999", True))
        self.assertEqual(session.registration.tail_choices, {12: "pets"})
        self.assertEqual(session.registration.tail_attempted, {"pets"})
        self.assertEqual(session.registration.tail_completed, {12})

    def _run_reconcile(self, *, changed_serial, target):
        session = PostMenuSession("batch", 0, "q1", next_step=1,
                                  state="PAUSED", bound_serial="127.0.0.1:5001")
        registration = session.registration
        registration.sms_requested_at = 123.0
        registration.code = "999999"
        registration.create_pressed = True
        if changed_serial:
            self.window.phone_serials[0] = "127.0.0.1:5002"
        calls = []
        old = tuple(PostMenuStep(str(i), Mock(side_effect=AssertionError("stale steps")))
                    for i in range(2))

        def factory(phone, otp, status, state):
            self.assertIs(state, registration)
            return tuple(PostMenuStep(str(i), lambda *_, n=i:
                                       calls.append((n, phone.serial, state)))
                         for i in range(2))

        self.window.post_menu_step_factories = {0: factory}
        self.window.post_menu_steps[0] = old
        with patch(
                "amazon_android.desktop.route_list_menu", return_value=None), patch(
                "amazon_android.desktop.resume_common_index", return_value=target):
            on_worker(self.window._run_post_menu, session, self.job, old, threading.Event())
        self.assertEqual([entry[0] for entry in calls], list(range(target, 2)))
        self.assertTrue(all(entry[1] == self.window.phone_serials[0] for entry in calls))
        self.assertTrue(all(entry[2] is registration for entry in calls))
        self.assertEqual((registration.sms_requested_at, registration.code,
                          registration.create_pressed), (123.0, "999999", True))
        self.assertEqual(session.bound_serial, self.window.phone_serials[0])
        self.assertEqual(session.state, "DONE")

    def test_resume_rebinds_changed_serial_even_when_screen_keeps_same_step(self):
        self._run_reconcile(changed_serial=True, target=1)

    def test_resume_rewind_keeps_sms_and_create_markers(self):
        self._run_reconcile(changed_serial=False, target=0)

    def test_change_us_continue_reads_current_screen_before_running_step(self):
        state = RegistrationState(flow_mode=CHANGE_US_FROM_START)
        session = PostMenuSession('batch', 0, 'q1', next_step=0, state='PAUSED',
                                  bound_serial='127.0.0.1:5001', registration=state)
        called = []
        steps = tuple(PostMenuStep(f'b{i} action', lambda *_, n=i: called.append(n))
                      for i in (1, 2, 3))
        self.window.post_menu_step_factories = {}
        self.window.post_menu_steps[0] = steps
        with patch('amazon_android.desktop.resume_change_us_index', return_value=2) as resume, \
             patch('amazon_android.desktop.build_change_us_steps', return_value=steps), \
             patch('amazon_android.isolated_reader.phone_reader', return_value=nullcontext()):
            on_worker(self.window._run_post_menu, session, self.job, steps, threading.Event())
        resume.assert_called_once()
        self.assertEqual(called, [3])
        self.assertEqual(session.state, 'DONE')

    def test_otp_browser_offer_occurs_only_after_screen_is_read(self):
        for needs_code in (True, False):
            with self.subTest(needs_code=needs_code):
                state = RegistrationState(flow_mode='create')
                session = PostMenuSession('batch', 0, 'q1', state='PAUSED',
                    bound_serial='127.0.0.1:5001', registration=state,
                    last_error='b11 nhập OTP: Không đọc được OTP bằng trình duyệt')
                called = []
                steps = (PostMenuStep('b11 nhập OTP', lambda *_: called.append('otp')),)
                self.window.post_menu_step_factories = {0: build_random_steps}
                self.window.post_menu_steps[0] = steps
                def reconcile(*_args):
                    state.resume_sms_needs_code = needs_code
                    return 0
                with patch('amazon_android.desktop.resume_common_index', side_effect=reconcile) as read, \
                     patch('amazon_android.isolated_reader.phone_reader', return_value=nullcontext()):
                    on_worker(self.window._run_post_menu, session, self.job, steps, threading.Event())
                read.assert_called_once()
                self.assertEqual(session.state, 'PAUSED' if needs_code else 'DONE')
                self.assertEqual(called, [] if needs_code else ['otp'])
                if needs_code:
                    self.assertIn('Màn SMS vẫn chờ mã', session.last_error)

    def test_manual_otp_repair_continues_with_confirmation_and_tail_for_both_modes(self):
        for mode in ('create', 'login'):
            with self.subTest(mode=mode):
                state = RegistrationState(flow_mode=mode, create_flow_seen=mode == 'create',
                    prefix_completed={1, 2, 3}, code='111111', sms_requested_at=123.0,
                    reload_completed={32, 33, 34, 36, 37, 38, 39} if mode == 'create' else set())
                steps = build_random_steps(CloudPhone('127.0.0.1:5001'), lambda _: None,
                                            registration=state)
                session = PostMenuSession('batch', 0, 'q1', state='PAUSED',
                    bound_serial='127.0.0.1:5001', registration=state,
                    next_step=next(i for i, step in enumerate(steps) if step.name.startswith('b5 ')))
                button = {'text': 'Create your Amazon account' if mode == 'create' else 'Verify mobile number',
                          'bounds': '[20,180][330,230]', 'class': 'android.widget.Button'}
                sms = [{'text': 'Verify mobile number', 'bounds': '[10,10][330,40]'},
                       {'text': 'Enter security code', 'bounds': '[20,50][330,80]'},
                       {'text': self.job.account.phone, 'bounds': '[20,85][330,115]'},
                       {'text': '222222', 'bounds': '[20,120][330,170]',
                        'class': 'android.widget.EditText'}, button]
                browse = {'content-desc': 'Browse menu Tab, 4 of 4', 'bounds': '[300,700][390,740]'}
                home = [browse]
                menu = [{'text': 'Shop by category', 'bounds': '[10,10][330,40]'}] + [
                    {'text': label, 'bounds': f'[20,{100+i*60}][330,{150+i*60}]'}
                    for i, label in enumerate(('Cats', 'Dogs', 'Pets'))]
                pressed = []; menu_open = [False]
                def read(*_args, **_kwargs):
                    return sms if not pressed else menu if menu_open[0] else home
                def confirm(_phone, target, *_args):
                    self.assertIs(target, button)
                    pressed.append(mode)
                def navigate(_phone, target, *_args):
                    menu_open[0] = target is browse
                def back(_phone, *args, **_kwargs):
                    if args[-1] == 'KEYCODE_BACK':
                        menu_open[0] = True
                self.window.post_menu_sessions[0] = session
                self.window.post_menu_step_factories = {0: build_random_steps}
                self.window.post_menu_steps[0] = steps
                with patch('amazon_android.isolated_reader.phone_reader', return_value=nullcontext()), \
                     patch('amazon_android.account_flow._read_nodes', side_effect=read), \
                     patch('amazon_android.account_flow._tap', side_effect=confirm), \
                     patch('amazon_android.account_flow._type_field') as type_field, \
                     patch('amazon_android.random_prefix._read_nodes', side_effect=read), \
                     patch('amazon_android.random_prefix.amazon_is_foreground', return_value=True), \
                     patch('amazon_android.random_prefix._scroll_up'), \
                     patch('amazon_android.random_prefix.cloud_adb', side_effect=back), \
                     patch('amazon_android.random_prefix._tap', side_effect=navigate), \
                     patch('amazon_android.post_menu._CombinedStop.wait', return_value=False):
                    on_worker(self.window._run_post_menu, session, self.job, steps, threading.Event())
                self.assertEqual(session.state, 'DONE', session.last_error)
                self.assertEqual(pressed, [mode])
                self.assertEqual(state.code, '222222')
                self.assertEqual(state.tail_completed, {12, 13, 14, 15})
                type_field.assert_not_called()

    def test_manual_sms_completion_on_home_resumes_b12_without_confirming_again(self):
        state = RegistrationState(flow_mode='create', create_flow_seen=True,
                                  sms_requested_at=123.0, code='222222')
        phone = CloudPhone('127.0.0.1:5001')
        steps = build_random_steps(phone, lambda _: None, registration=state)
        current = next(i for i, step in enumerate(steps) if step.name == 'b11 nhập OTP')
        home = [{'content-desc': 'Browse menu Tab, 4 of 4', 'bounds': '[300,700][390,740]'}]
        with patch('amazon_android.account_flow._read_nodes', return_value=home):
            target = resume_common_index(phone, steps, current,
                AttemptDeadline(None),
                threading.Event(), state, self.job)
        self.assertTrue(steps[target].name.startswith('b12 '))
        self.assertTrue(state.manual_sms_completed)
        self.assertFalse(state.create_pressed)
        with patch('amazon_android.random_prefix._read_nodes', return_value=[
                {'text': 'Shop by category', 'bounds': '[10,10][330,40]'}]), \
             patch('amazon_android.random_prefix.amazon_is_foreground', return_value=True):
            steps[target].action(self.job, AttemptDeadline(None),
                Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False)))
        self.assertEqual(state.tail_completed, {12})

    def test_create_resume_at_sms_restores_missing_create_marker(self):
        state = RegistrationState(flow_mode='create', prefix_completed={1, 2, 3})
        phone = CloudPhone('127.0.0.1:5001')
        steps = build_random_steps(phone, lambda _: None, registration=state)
        current = next(i for i, step in enumerate(steps) if step.name.startswith('b10 '))
        sms = [{'text': label, 'bounds': f'[20,{i*45}][330,{i*45+40}]'}
               for i, label in enumerate(('Verify mobile number', 'Enter security code',
                                          self.job.account.phone,
                                          'Create your Amazon account'))]
        with patch('amazon_android.account_flow._read_nodes', return_value=sms):
            target = resume_common_index(phone, steps, current,
                AttemptDeadline(None), threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b10 Send code by SMS')
        self.assertTrue(state.create_flow_seen)
        self.assertFalse(state.login_jump_seen)

    def test_resume_sms_recognizes_manual_code_before_offering_browser(self):
        state = RegistrationState(flow_mode='create')
        phone = CloudPhone('127.0.0.1:5001')
        steps = build_random_steps(phone, lambda _: None, registration=state)
        current = next(i for i, step in enumerate(steps) if step.name == 'b11 nhập OTP')
        field = {'text': '222222', 'class': 'android.widget.EditText',
                 'bounds': '[20,150][300,190]'}
        sms = [{'text': label, 'bounds': f'[20,{i*45}][330,{i*45+40}]'} for i, label in
               enumerate(('Verify mobile number', 'Enter security code', self.job.account.phone,
                          'Create your Amazon account'))] + [field]
        with patch('amazon_android.account_flow._read_nodes', return_value=sms):
            target = resume_common_index(phone, steps, current, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b11b hoàn tất xác minh SMS')
        self.assertEqual(state.code, '222222')
        self.assertFalse(state.resume_sms_needs_code)

    def test_resume_sms_without_manual_code_marks_browser_fallback_needed(self):
        state = RegistrationState(flow_mode='create')
        phone = CloudPhone('127.0.0.1:5001')
        steps = build_random_steps(phone, lambda _: None, registration=state)
        current = next(i for i, step in enumerate(steps) if step.name == 'b11 nhập OTP')
        sms = [{'text': label, 'bounds': f'[20,{i*45}][330,{i*45+40}]'} for i, label in
               enumerate(('Verify mobile number', 'Enter security code', self.job.account.phone,
                          'Create your Amazon account'))]
        with patch('amazon_android.account_flow._read_nodes', return_value=sms):
            resume_common_index(phone, steps, current, AttemptDeadline(None),
                                threading.Event(), state, self.job)
        self.assertTrue(state.resume_sms_needs_code)

    def test_manual_resume_rejects_different_phone_row_before_advancing(self):
        from amazon_android.core import ToolError
        from amazon_android.post_menu import AttemptDeadline
        state = RegistrationState(flow_mode='login', code='111111')
        phone = CloudPhone('127.0.0.1:5001')
        steps = build_random_steps(phone, lambda _: None, registration=state)
        current = next(i for i, step in enumerate(steps) if step.name.startswith('b5 '))
        sms = [{'text': 'Verify mobile number'}, {'text': 'Enter security code'},
               {'text': '12025550999'}]
        with patch('amazon_android.account_flow._read_nodes', return_value=sms):
            with self.assertRaisesRegex(ToolError, 'SĐT'):
                resume_common_index(phone, steps, current, AttemptDeadline(None),
                                    threading.Event(), state, self.job)
        self.assertEqual(state.code, '111111')

    def test_forward_resume_does_not_skip_random_prefix_views(self):
        session = PostMenuSession('batch', 0, 'q1', next_step=0, state='PAUSED')
        called = []
        steps = tuple(PostMenuStep(f'b{i} ngẫu nhiên', lambda *_: called.append('tap'))
                      for i in (1, 2, 3)) + (PostMenuStep('b4 Sign In', lambda *_: None),)
        session.run(self.job, steps, lambda *_: None, threading.Event(),
                    reconcile=lambda *_: (3, steps))
        self.assertEqual(session.state, 'PAUSED')
        self.assertEqual(session.next_step, 0)
        self.assertEqual(called, [])

    def test_resume_prefix_uses_manually_reached_verified_sms_screen(self):
        state = RegistrationState(flow_mode='create')
        phone = CloudPhone('127.0.0.1:5001')
        steps = tuple(PostMenuStep(f'b{n} {label}', lambda *_: None) for n, label in (
            (1, 'ngẫu nhiên'), (2, 'ngẫu nhiên'), (3, 'ngẫu nhiên'), (4, 'Sign In'),
            (10, 'Send code by SMS'), (11, 'nhập OTP')))
        sms = [{'text': label, 'bounds': f'[20,{i*45}][330,{i*45+40}]'}
               for i, label in enumerate(('Verify mobile number', 'Enter security code',
                                           self.job.account.phone, 'Create your Amazon account'))]
        with patch('amazon_android.account_flow._read_nodes', return_value=sms):
            target = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b10 Send code by SMS')
        self.assertEqual(state.prefix_completed, {1, 2, 3})
        session = PostMenuSession('batch', 0, 'q1', state='PAUSED', registration=state)
        session.run(self.job, steps, lambda *_: None, threading.Event(),
                    reconcile=lambda *_: (target, steps))
        self.assertEqual(session.state, 'DONE')

    def test_resume_tail_adopts_manually_reached_marketplace_settings(self):
        state = RegistrationState(flow_mode='create')
        phone = CloudPhone('127.0.0.1:5001')
        steps = tuple(PostMenuStep(f'b{n} step', lambda *_: None)
                      for n in range(12, 23))
        nodes = [{'text': label, 'bounds': f'[20,{i*50}][300,{i*50+30}]'} for i, label in
                 enumerate(('Country/Region and Language', 'Country/Region:',
                            'United States', 'Language', 'Done'))]
        with patch('amazon_android.marketplace_flow._read', return_value=nodes):
            target = resume_common_index(phone, steps, 2, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b21 step')
        self.assertEqual(state.tail_completed, {12, 13, 14, 15})
        self.assertEqual(state.marketplace_completed, {16, 17, 18, 19, 20})
        session = PostMenuSession('batch', 0, 'q1', next_step=2, state='PAUSED',
                                  registration=state)
        session.run(self.job, steps, lambda *_: None, threading.Event(),
                    reconcile=lambda *_: (target, steps))
        self.assertEqual(session.state, 'DONE')

    def test_paused_b37_resumes_same_step_without_registration_read(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create',
                                  reload_completed={32, 33, 34, 36})
        called = []
        steps = (PostMenuStep('b11b hoàn tất xác minh SMS', lambda *_: None),
                 PostMenuStep('b37 thêm phương thức thanh toán',
                              lambda *_: called.append('b37')))
        session = PostMenuSession('batch', 0, 'q1', next_step=1,
                                  state='PAUSED', registration=state)
        with patch('amazon_android.account_flow._read_nodes',
                   side_effect=AssertionError('registration reread')):
            session.run(self.job, steps, lambda *_: None, threading.Event(),
                        reconcile=lambda current, job, deadline, stop:
                            (resume_common_index(phone, steps, current, deadline,
                                                 stop, state, job), steps))
        self.assertEqual(called, ['b37'])
        self.assertEqual(session.state, 'DONE')
        self.assertEqual(state.reload_completed, {32, 33, 34, 36})

    def test_resume_marketplace_adopts_manually_selected_us_on_this_phone(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create', tail_completed={12, 13, 14, 15})
        steps = tuple(PostMenuStep(f'b{n} step', lambda *_: None) for n in range(16, 23))
        nodes = [{'text': label, 'bounds': f'[20,{i*50}][300,{i*50+30}]'} for i, label in
                 enumerate(('Country/Region and Language', 'Country/Region:',
                            'United States', 'Language', 'English', 'Done'))]
        with patch('amazon_android.marketplace_flow._read', return_value=nodes):
            target = resume_common_index(phone, steps, 1, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b21 step')
        self.assertEqual(state.marketplace_completed, {16, 17, 18, 19, 20})
        session = PostMenuSession('batch', 0, 'q1', next_step=1, state='PAUSED',
                                  registration=state)
        session.run(self.job, steps, lambda *_: None, threading.Event(),
                    reconcile=lambda *_: (target, steps))
        self.assertEqual(session.state, 'DONE')

    def test_resume_marketplace_rewinds_when_user_reopens_country_list(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create',
                                  marketplace_completed={16, 17, 18, 19, 20},
                                  marketplace_done_sent=True)
        steps = tuple(PostMenuStep(f'b{n} step', lambda *_: None) for n in range(16, 23))
        nodes = [{'text': label, 'bounds': f'[20,{i*50}][300,{i*50+30}]'} for i, label in
                 enumerate(('Countries/regions available in English', 'United States', 'Canada'))]
        with patch('amazon_android.marketplace_flow._read', return_value=nodes):
            target = resume_common_index(phone, steps, 5, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b20 step')
        self.assertEqual(state.marketplace_completed, {16, 17, 18, 19})
        self.assertFalse(state.marketplace_done_sent)

    def test_all_twelve_phones_reconcile_marketplace_independently(self):
        steps = tuple(PostMenuStep(f'b{n} step', lambda *_: None) for n in range(16, 23))
        nodes = [{'text': label, 'bounds': f'[20,{i*50}][300,{i*50+30}]'} for i, label in
                 enumerate(('Country/Region and Language', 'Country/Region:',
                            'United States', 'Language', 'Done'))]
        states = [RegistrationState(flow_mode='create') for _ in range(12)]
        with patch('amazon_android.marketplace_flow._read', return_value=nodes) as read:
            for index, state in enumerate(states):
                phone = CloudPhone(f'127.0.0.1:{5001 + index}')
                target = resume_common_index(phone, steps, 1, AttemptDeadline(None),
                                             threading.Event(), state, self.job)
                self.assertEqual(target, 5)
        self.assertEqual([call.args[0].serial for call in read.call_args_list],
                         [f'127.0.0.1:{5001+i}' for i in range(12)])
        self.assertEqual(len({id(state.marketplace_completed) for state in states}), 12)
        self.assertTrue(all(state.marketplace_completed == {16, 17, 18, 19, 20}
                            for state in states))

    def test_resume_adopts_manually_opened_card_form(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        called = []
        numbers = (27, 28, 29, 30, 31, 32, 33, 34, 36, 37, 38, 39)
        steps = tuple(PostMenuStep(f'b{n} action',
                                   lambda *_args, n=n: called.append(n)) for n in numbers)
        session = PostMenuSession('batch', 0, 'q1', next_step=0,
                                  state='PAUSED', registration=state)
        card_form = [{'text': label, 'bounds': f'[20,{i*50}][300,{i*50+30}]'}
                     for i, label in enumerate(('Card number', 'Expiration date',
                                                'Name on card'))]
        with patch('amazon_android.marketplace_flow._read_text_region',
                   return_value=card_form):
            session.run(self.job, steps, lambda *_: None, threading.Event(),
                        reconcile=lambda current, job, deadline, stop:
                            (resume_common_index(phone, steps, current, deadline,
                                                 stop, state, job), steps),
                        stop_after_step=threading.Event())
        self.assertEqual(called, [38, 39])
        self.assertEqual(state.create_address_completed, {27, 28, 29, 30, 31})
        self.assertEqual(state.reload_completed, {32, 33, 34, 36, 37})

    def test_resume_adopts_matching_card_fields_entered_manually(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        account = AccountData('12025550123', 'Example User', 'Password!',
                              'https://example.test/otp', '4000000000000001|12|2030')
        job = RunJob(0, 'batch', None, account=account)
        steps = tuple(PostMenuStep(f'b{n} action', lambda *_: None) for n in (37, 38, 39))
        values = (('Card number', 100), ('•••• 0001', 140),
                  ('Expiration date', 200), ('12/30', 240),
                  ('Name on card', 300), ('Example User', 340), ('Add and continue', 400))
        nodes = [{'text': text, 'bounds': f'[20,{y}][300,{y+30}]'} for text, y in values]
        with patch('amazon_android.marketplace_flow._read_text_region', return_value=nodes):
            target = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         threading.Event(), state, job)
        self.assertEqual(steps[target].name, 'b38 action')
        self.assertEqual(state.reload_card_fields_sent, {0, 1, 2})

    def test_resume_does_not_assume_an_unmasked_four_digit_card_is_complete(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        account = AccountData('12025550123', 'Example User', 'Password!',
                              'https://example.test/otp', '4000000000000001|12|2030')
        job = RunJob(0, 'batch', None, account=account)
        steps = (PostMenuStep('b38 action', lambda *_: None),)
        values = (('Card number', 100), ('0001', 140), ('Expiration date', 200),
                  ('Name on card', 300))
        nodes = [{'text': text, 'bounds': f'[20,{y}][300,{y+30}]'} for text, y in values]
        with patch('amazon_android.marketplace_flow._read_text_region', return_value=nodes):
            resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                threading.Event(), state, job)
        self.assertEqual(state.reload_card_fields_sent, set())

    def test_login_card_only_continue_adopts_manually_opened_card_form(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='login', login_followup='card_only',
                                  marketplace_completed={22})
        called = []
        steps = tuple(PostMenuStep(f'b{n} action',
                                   lambda *_args, n=n: called.append(n))
                      for n in (32, 33, 34, 36, 37, 38))
        session = PostMenuSession('batch', 0, 'q1', next_step=0,
                                  state='PAUSED', registration=state)
        card_form = [{'text': label, 'bounds': f'[20,{i*50}][300,{i*50+30}]'}
                     for i, label in enumerate(('Card number', 'Expiration date',
                                                'Name on card'))]
        with patch('amazon_android.marketplace_flow._read_text_region',
                   return_value=card_form):
            session.run(self.job, steps, lambda *_: None, threading.Event(),
                        reconcile=lambda current, job, deadline, stop:
                            (resume_common_index(phone, steps, current, deadline,
                                                 stop, state, job), steps))
        self.assertEqual(session.state, 'DONE')
        self.assertEqual(called, [38])
        self.assertEqual(state.reload_completed, {32, 33, 34, 36, 37})

    def test_resume_b28_recognizes_number_already_on_screen(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create',
                                  create_address_proxy_prefix='3654')
        steps = (PostMenuStep('b28 action', lambda *_: None),
                 PostMenuStep('b29 action', lambda *_: None))
        form = [{'text': 'Street address', 'bounds': '[20,100][300,130]'},
                {'text': '3654', 'bounds': '[20,150][300,180]'}]
        with patch('amazon_android.marketplace_flow._read_text_region',
                   return_value=form):
            target = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(target, 0)
        self.assertTrue(state.create_address_prefix_sent)
        self.assertEqual(state.create_address_prefix, '3654')

    def test_resume_b28_clears_stale_selected_marker_when_street_is_blank(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create', create_address_prefix='3654',
                                  create_address_prefix_sent=True,
                                  create_address_prefix_sent_at=123,
                                  create_address_suggestion_tapped_at=124)
        steps = (PostMenuStep('b28 action', lambda *_: None),)
        nodes = [{'text': 'Street address', 'bounds': '[20,100][300,130]'},
                 {'text': 'Street address or P.O. Box', 'bounds': '[20,145][300,175]'},
                 {'text': 'Unit or suite number', 'bounds': '[20,220][300,250]'}]
        with patch('amazon_android.marketplace_flow._read_text_region', return_value=nodes):
            target = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(target, 0)
        self.assertIsNone(state.create_address_suggestion_tapped_at)
        self.assertEqual(state.create_address_prefix_sent_at, 0)

    def test_resume_payment_rewinds_to_address_form_when_user_returns_there(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create', create_address_completed=set(range(23, 32)),
                                  create_address_suggestion_tapped_at=1,
                                  reload_completed={32, 33, 34, 36})
        steps = tuple(PostMenuStep(f'b{n} action', lambda *_: None)
                      for n in (27, 28, 29, 30, 31, 32, 33, 34, 36, 37, 38))
        nodes = [{'text': 'Street address', 'bounds': '[20,100][300,130]'},
                 {'text': 'Street address or P.O. Box', 'bounds': '[20,145][300,175]'}]
        with patch('amazon_android.marketplace_flow._read_text_region', return_value=nodes):
            target = resume_common_index(phone, steps, 9, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b28 action')
        self.assertEqual(state.create_address_completed, set(range(23, 28)))
        self.assertEqual(state.reload_completed, set())
        self.assertIsNone(state.create_address_suggestion_tapped_at)

    def test_resume_detects_manually_selected_address_and_checked_default(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        steps = tuple(PostMenuStep(f'b{n} action', lambda *_: None) for n in (27, 28, 29, 30))
        label = {'text': 'Make this my default address', 'bounds': '[60,400][300,430]',
                 'vision': 'true'}
        nodes = [label, {'text': '98103', 'bounds': '[20,220][120,250]', 'vision': 'true'}]
        image = Image.new('RGB', (400, 600), 'white')
        ImageDraw.Draw(image).rectangle((33, 407, 49, 423), fill='#0082ba')
        raw = BytesIO(); image.save(raw, format='PNG')
        with patch('amazon_android.marketplace_flow._read_text_region', return_value=nodes), \
             patch('amazon_android.account_flow.cloud_screenshot', return_value=raw.getvalue()):
            target = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b30 action')
        self.assertEqual(state.create_address_completed, {27, 28, 29})

    def test_resume_from_random_step_adopts_manually_selected_address_form(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        names = ['b1 browse', 'b2 browse', 'b3 browse', 'b4 Sign In', 'b4a focus',
                 'b11 enter', 'b11a focus', 'b11b confirm'] + [
                     f'b{number} action' for number in range(12, 31)]
        steps = tuple(PostMenuStep(name, lambda *_: None) for name in names)
        nodes = [{'text': 'Make this my default address', 'bounds': '[60,400][300,430]'},
                 {'text': '98103', 'bounds': '[20,220][120,250]'}]
        with patch('amazon_android.marketplace_flow._read_text_region', return_value=nodes):
            target = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b29 action')
        self.assertEqual(state.prefix_completed, {1, 2, 3})
        self.assertEqual(state.tail_completed, {12, 13, 14, 15})
        self.assertEqual(state.marketplace_completed, set(range(16, 23)))
        self.assertEqual(state.create_address_completed, set(range(23, 29)))
        session = PostMenuSession('batch', 0, 'q1', state='PAUSED', registration=state)
        session.run(self.job, steps, lambda *_: None, threading.Event(),
                    reconcile=lambda *_: (target, steps))
        self.assertEqual(session.state, 'DONE')

    def test_resume_suffixed_otp_step_adopts_manually_opened_address(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        steps = tuple(PostMenuStep(name, lambda *_: None) for name in
                      ('b11a focus', 'b11b confirm', 'b12 menu', 'b13 browse',
                       'b14 browse', 'b15 browse', 'b16 account', 'b17 locale',
                       'b18 settings', 'b19 find US', 'b20 select US', 'b21 Done',
                       'b22 account', 'b23 Account', 'b24 address', 'b25 open',
                       'b26 add address', 'b27 manual', 'b28 street', 'b29 checkbox'))
        nodes = [{'text': 'Street address', 'bounds': '[20,100][300,130]'},
                 {'text': 'Street address or P.O. Box', 'bounds': '[20,145][300,175]'}]
        with patch('amazon_android.marketplace_flow._read_text_region', return_value=nodes):
            target = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b28 street')

    def test_resume_b31_accepts_account_screen_after_manual_tab(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        steps = (PostMenuStep('b31 action', lambda *_: None),
                 PostMenuStep('b32 action', lambda *_: None))
        account = [{'text': 'Your Orders', 'bounds': '[20,100][300,130]'},
                   {'text': 'Your Addresses', 'bounds': '[20,150][300,180]'}]
        with patch('amazon_android.marketplace_flow._read_text_region',
                   return_value=account):
            target = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(target, 1)
        self.assertIn(31, state.create_address_completed)

    def test_manually_selected_us_resumes_continue_instead_of_old_country_error(self):
        state = RegistrationState(flow_mode='create')
        phone = CloudPhone('127.0.0.1:5001')
        steps = build_random_steps(phone, lambda _: None, registration=state)
        current = next(i for i, step in enumerate(steps) if step.name.startswith('b6 '))
        form = [{'text': 'Sign in or create account'},
                {'text': 'Enter mobile number or email'}, {'text': 'Continue'}, {'text': 'US +1'},
                {'text': self.job.account.phone, 'class': 'android.widget.EditText',
                 'bounds': '[20,100][330,160]'}]
        with patch('amazon_android.account_flow._read_nodes', return_value=form):
            target = resume_common_index(phone, steps, current, AttemptDeadline(None),
                                        threading.Event(), state, self.job)
        self.assertEqual(steps[target].name, 'b7 Continue')


    def test_before_b1_uses_direct_screen_after_limited_read_failures(self):
        from amazon_android import account_flow
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        steps = (PostMenuStep('b1 random', lambda *_: None),
                 PostMenuStep('b4 Sign In', lambda *_: None))
        stop = threading.Event()
        with patch.object(account_flow, '_read_nodes_once',
                          side_effect=account_flow._UiReadIncomplete('read failed')) as read, \
             patch.object(account_flow, '_read_visual_nodes', return_value=[]) as visual, \
             patch.object(stop, 'wait', return_value=False):
            result = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         stop, state, self.job)
        self.assertEqual(result, 0)
        self.assertEqual(read.call_count, 3)
        self.assertEqual(visual.call_count, 1)
        self.assertEqual(visual.call_args.args[0], phone)
        self.assertFalse(state.prefix_completed)

    def test_before_b1_reports_unreadable_screen_after_fallback_fails(self):
        from amazon_android import account_flow
        from amazon_android.core import ToolError
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        steps = (PostMenuStep('b1 random', lambda *_: None),
                 PostMenuStep('b4 Sign In', lambda *_: None))
        stop = threading.Event()
        with patch.object(account_flow, '_read_nodes_once',
                          side_effect=account_flow._UiReadIncomplete('read failed')) as read, \
             patch.object(account_flow, '_read_visual_nodes',
                          side_effect=account_flow._UiReadIncomplete('image failed')), \
             patch.object(stop, 'wait', return_value=False):
            with self.assertRaisesRegex(ToolError, 'trước b1'):
                resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                    stop, state, self.job)
        self.assertEqual(read.call_count, 3)
        self.assertFalse(state.prefix_completed)

    def test_before_b1_uses_direct_screen_after_timed_out_reader(self):
        from subprocess import TimeoutExpired
        from amazon_android import account_flow
        from amazon_android.core import ToolError
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create')
        steps = (PostMenuStep('b1 random', lambda *_: None),
                 PostMenuStep('b4 Sign In', lambda *_: None))
        error = ToolError('read timed out')
        error.__cause__ = TimeoutExpired('read', 1)
        stop = threading.Event()
        with patch.object(account_flow, '_read_nodes_once', side_effect=error) as read, \
             patch.object(account_flow, '_read_visual_nodes', return_value=[]) as visual, \
             patch.object(stop, 'wait', return_value=False):
            result = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         stop, state, self.job)
        self.assertEqual(result, 0)
        self.assertEqual(read.call_count, 3)
        visual.assert_called_once()

    def test_resume_b26_address_list_with_existing_addresses_does_not_skip(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create', create_address_completed={23, 24, 25})
        steps = tuple(PostMenuStep(f'b{n} action', lambda *_: None)
                      for n in (26, 27, 28, 29, 30, 31))
        nodes = [{'text': text, 'bounds': f'[20,{i*50}][300,{i*50+30}]'}
                 for i, text in enumerate(('Your Addresses', 'Add a new address',
                                           'Personal Addresses'))]
        with patch('amazon_android.marketplace_flow._read_text_region', return_value=nodes):
            target = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(target, 0)
        self.assertEqual(state.create_address_completed, {23, 24, 25})

    def test_resume_b26_adopts_manual_next_screen(self):
        phone = CloudPhone('127.0.0.1:5001')
        state = RegistrationState(flow_mode='create', create_address_completed={23, 24, 25})
        steps = tuple(PostMenuStep(f'b{n} action', lambda *_: None)
                      for n in (26, 27, 28))
        nodes = [{'text': 'Enter an address manually', 'bounds': '[20,600][300,630]'}]
        with patch('amazon_android.marketplace_flow._read_text_region', return_value=nodes):
            target = resume_common_index(phone, steps, 0, AttemptDeadline(None),
                                         threading.Event(), state, self.job)
        self.assertEqual(target, 1)
        self.assertIn(26, state.create_address_completed)

if __name__ == "__main__":
    unittest.main()
