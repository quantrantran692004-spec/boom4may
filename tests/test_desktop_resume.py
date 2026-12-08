from worker_helpers import on_worker
import unittest
import queue
import threading
from unittest.mock import Mock, patch

from amazon_android.desktop import Window, _automatic_resume_slots
from amazon_android.batch_state import BatchDraft
from amazon_android.runner import AccountData, RunJob
from amazon_android.post_menu import PostMenuSession, PostMenuStep
from amazon_android.settings import CHANGE_US_FROM_START, LOGIN_BY_WEB, REG_BY_WEB, AppSettings


class DesktopResumeTests(unittest.TestCase):
    def test_continue_reads_screen_before_offering_browser_otp(self):
        window = Window.__new__(Window)
        window._previous_work_busy = Mock(return_value=False)
        window._edited_locked_rows = set()
        session = PostMenuSession('batch', 0, 'q1', state='PAUSED',
                                  last_error='b11 nhập OTP: Không đọc được OTP bằng trình duyệt')
        window.post_menu_sessions = {0: session}
        window.phone_stop_after_step = {}
        window.jobs = {0: RunJob(0, 'batch', None)}
        window._read_browser_otp = Mock()
        window._start_post_menu = Mock()
        window._continue_profile(0)
        window._read_browser_otp.assert_not_called()
        window._start_post_menu.assert_called_once_with(0)

    def test_web_ready_starts_browser_connection_for_its_profile(self):
        window = Window.__new__(Window)
        window.settings = AppSettings(account_flow_mode=REG_BY_WEB)
        window.registry = Mock(get=Mock(return_value={"flow_mode": REG_BY_WEB,
                                                        "stage": "WEB_READY"}))
        window.jobs = {0: RunJob(0, "batch", None)}
        window.post_menu_sessions = {}
        window.cancel = threading.Event()
        with patch.object(window, "_start_web_connect") as connect:
            window._start_post_menu(0)
        connect.assert_called_once_with(0)

    def test_web_connection_keeps_exact_profile_serial(self):
        window = Window.__new__(Window)
        events = queue.Queue()
        serials = {}
        registry = Mock(get=Mock(return_value={"name": "q1", "device_id": "ACNq1",
                                               "stage": "WEB_READY"}))
        context = {"registry": registry, "events": events, "serials": serials,
                   "stop": threading.Event(), "phone_stop": threading.Event()}
        job = RunJob(0, "batch", None)
        with patch("amazon_android.desktop.retry_preparation") as resume, \
             patch("amazon_android.desktop.open_adb_shell",
                   return_value={"serial": "127.0.0.1:5001"}) as shell, \
             patch("amazon_android.desktop.collapse_terminal_panel") as collapse:
            window._run_web_connect(job, context)
        self.assertEqual(serials, {0: "127.0.0.1:5001"})
        shell.assert_called_once()
        self.assertEqual(shell.call_args.args[:2], ("q1", "ACNq1"))
        collapse.assert_called_once_with("q1", "ACNq1", stop=context["stop"])
        self.assertEqual(events.get_nowait()[2], "web_connected")
        self.assertTrue(resume.called)

    def test_web_connection_builds_browse_before_sign_in(self):
        window = Window.__new__(Window)
        window.settings = AppSettings(account_flow_mode=REG_BY_WEB)
        window.registry = Mock(get=Mock(return_value={"flow_mode": REG_BY_WEB,
                                                        "stage": "WEB_READY"}))
        window.jobs = {0: RunJob(0, "batch", None)}
        window.post_menu_sessions = {}
        window.post_menu_step_factories = {}
        window.post_menu_workers = {}
        window.post_menu_steps = {}
        window.post_menu_stops = {}
        window.post_menu_resume_after_stop = set()
        window.phone_stop_after_step = {}
        window.phone_serials = {0: "127.0.0.1:5001"}
        window.menu_opened_at = {}
        window.cancel = threading.Event()
        window.events = queue.Queue()
        window.otp_events = queue.Queue()
        window.otp_status_events = queue.Queue()
        window.values = [{"profile_name": Mock(get=Mock(return_value="q1"))}]
        with patch("amazon_android.desktop.threading.Thread") as thread:
            window._start_post_menu(0, web_connected=True)
        self.assertEqual(window.post_menu_sessions[0].registration.flow_mode, REG_BY_WEB)
        self.assertEqual([s.name.split()[0] for s in window.post_menu_steps[0]],
                         ["b1", "b2", "b2a", "b2b", "b3", "b4", "b5", "b6", "b7", "b8", "b9", "b9a",
                          "b10", "b11", "b12", "b13", "b14", "b15", "b16", "b17"])
        thread.return_value.start.assert_called_once()
        window.post_menu_sessions = {}
        window.post_menu_steps = {}
        window.post_menu_workers = {}
        window.manual_slots = {('batch', 0)}
        with patch('amazon_android.desktop.threading.Thread'):
            window._start_post_menu(0, web_connected=True)
        self.assertEqual(window.post_menu_sessions[0].state, 'PAUSED')
        self.assertEqual(window.post_menu_sessions[0].registration.flow_mode, REG_BY_WEB)

    def test_create_session_snapshots_b13_pause_setting(self):
        window = Window.__new__(Window)
        window.settings = AppSettings(pause_before_b13=True, two_fa_enabled=True)
        window.post_menu_step_factories = {
            0: lambda *_: (PostMenuStep("b12 mở menu", lambda *_: None),
                          PostMenuStep("b13 chọn mục", lambda *_: None))}
        window.root = Mock()
        window.post_menu_sessions = {}
        window.post_menu_steps = {}
        window.post_menu_workers = {}
        window.post_menu_stops = {}
        window.phone_stop_after_step = {}
        window.post_menu_resume_after_stop = set()
        window.otp_events = queue.Queue()
        window.otp_status_events = queue.Queue()
        window.cancel = threading.Event()
        window.events = queue.Queue()
        account = AccountData("12025550123", "Example User", "Example456!",
                              "https://apifc.net/smsrecord?token=q1")
        window.jobs = {0: RunJob(0, "batch", None, account=account)}
        window.phone_serials = {0: "127.0.0.1:5001"}
        window.values = [{"profile_name": Mock(get=Mock(return_value="q1"))}]
        window.menu_opened_at = {}

        with patch('amazon_android.desktop.threading.Thread'):
            window._start_post_menu(0)
            session = window.post_menu_sessions[0]
            self.assertEqual(session.registration.flow_mode, "create")
            self.assertTrue(session.registration.pause_before_b13)
            self.assertTrue(session.registration.two_fa_enabled)
            session.state = "PAUSED"
            session.attempts = 1
            window.post_menu_workers = {}
            window.settings = AppSettings(pause_before_b13=False)
            window._start_post_menu(0)
        self.assertTrue(session.registration.pause_before_b13)
        self.assertTrue(session.registration.two_fa_enabled)
        window.post_menu_sessions = {}
        window.post_menu_steps = {}
        window.post_menu_workers = {}
        with patch('amazon_android.desktop.threading.Thread'):
            window._start_post_menu(0, resume_current=True)
        self.assertEqual(window.post_menu_sessions[0].state, 'PAUSED')

    def test_change_us_flow_accepts_proxy_rows_before_b1_guidance(self):
        window = Window.__new__(Window)
        window.settings = AppSettings(account_flow_mode=CHANGE_US_FROM_START)
        window.registry = Mock()
        window.draft = BatchDraft(proxy_count=2, account_count=0)
        window.count = Mock(get=Mock(return_value="2"))
        window.values = [{key: Mock(get=Mock(return_value=value)) for key, value in {
            "host": f"proxy{i}.example", "port": "1001", "username": "user",
            "proxy_password": "secret"}.items()} for i in range(2)]
        self.assertEqual(window._input_issue(), "")
        window.settings = AppSettings()
        self.assertIn("Chưa có hàng Amazon", window._input_issue())

    def test_reg_by_web_requires_only_proxy_rows(self):
        window = Window.__new__(Window)
        window.settings = AppSettings(account_flow_mode=REG_BY_WEB)
        window.registry = Mock()
        window.draft = BatchDraft(proxy_count=1, account_count=0)
        window.count = Mock(get=Mock(return_value="1"))
        window.values = [{key: Mock(get=Mock(return_value=value)) for key, value in {
            "host": "proxy.example", "port": "1001", "username": "user",
            "proxy_password": "secret"}.items()}]
        self.assertEqual(window._input_issue(), "")

    def test_login_by_web_requires_only_proxy_rows_before_browser(self):
        window = Window.__new__(Window)
        window.settings = AppSettings(account_flow_mode=LOGIN_BY_WEB)
        window.registry = Mock()
        window.draft = BatchDraft(proxy_count=1, account_count=0)
        window.count = Mock(get=Mock(return_value="1"))
        window.values = [{key: Mock(get=Mock(return_value=value)) for key, value in {
            "host": "proxy.example", "port": "1001", "username": "user",
            "proxy_password": "secret"}.items()}]
        self.assertEqual(window._input_issue(), "")

    def test_login_by_web_ready_connects_browser(self):
        window = Window.__new__(Window)
        window.settings = AppSettings(account_flow_mode=LOGIN_BY_WEB)
        window.registry = Mock(get=Mock(return_value={"flow_mode": LOGIN_BY_WEB,
                                                        "stage": "WEB_READY"}))
        window.jobs = {0: RunJob(0, "batch", None)}
        window.post_menu_sessions = {}
        window.cancel = threading.Event()
        with patch.object(window, "_start_web_connect") as connect:
            window._start_post_menu(0)
        connect.assert_called_once_with(0)

    def test_change_us_flow_builds_separate_b1_to_b17_without_amazon_rows(self):
        window = Window.__new__(Window)
        window.settings = AppSettings(account_flow_mode=CHANGE_US_FROM_START)
        window.post_menu_step_factories = {}
        window.root = Mock()
        window.post_menu_sessions = {}
        window.post_menu_steps = {}
        window.post_menu_workers = {}
        window.post_menu_stops = {}
        window.phone_stop_after_step = {}
        window.post_menu_resume_after_stop = set()
        window.otp_events = queue.Queue()
        window.otp_status_events = queue.Queue()
        window.cancel = threading.Event()
        window.events = queue.Queue()
        window.jobs = {i: RunJob(i, "batch", None) for i in range(2)}
        window.phone_serials = {i: f"127.0.0.1:{5001 + i}" for i in range(2)}
        window.values = [{"profile_name": Mock(get=Mock(return_value=f"q{i + 1}"))}
                         for i in range(2)]
        window.menu_opened_at = {}

        with patch('amazon_android.desktop.threading.Thread') as thread:
            for index in range(2):
                window._start_post_menu(index)

        first, second = window.post_menu_sessions[0], window.post_menu_sessions[1]
        self.assertIsNot(first, second)
        self.assertEqual((first.state, first.next_step), ("READY", 0))
        self.assertEqual((second.state, second.next_step), ("READY", 0))
        self.assertEqual(first.registration.flow_mode, CHANGE_US_FROM_START)
        self.assertEqual(second.registration.flow_mode, CHANGE_US_FROM_START)
        self.assertIsNot(window.post_menu_steps[0], window.post_menu_steps[1])
        self.assertEqual(len(window.post_menu_steps[0]), 17)
        self.assertEqual(len(window.post_menu_steps[1]), 17)
        self.assertEqual(thread.call_count, 2)

        window.settings = AppSettings(account_flow_mode="create")
        with patch('amazon_android.desktop.threading.Thread'):
            window._start_post_menu(0)
        self.assertEqual(window.post_menu_sessions[0].registration.flow_mode,
                         CHANGE_US_FROM_START)
        self.assertEqual(window.post_menu_sessions[0].next_step, 0)

    def test_403_browser_recovery_uses_only_paused_machine_url(self):
        window = Window.__new__(Window)
        window.root = None
        accounts = [AccountData("12025550123", "Example User", "Example456!",
                                f"https://apifc.net/smsrecord?token=q{i + 1}")
                    for i in range(2)]
        window.jobs = {i: RunJob(i, "batch", None, account=account)
                       for i, account in enumerate(accounts)}
        with patch("amazon_android.desktop.messagebox.askyesnocancel", return_value=True), \
             patch("amazon_android.desktop.webbrowser.open", return_value=True) as opened, \
             patch("amazon_android.desktop.simpledialog.askstring", return_value=
                   "yes|Amazon: 123456 is your sign-in code."):
            self.assertTrue(window._read_browser_otp(1))
        opened.assert_called_once_with(accounts[1].otp_url)
        self.assertEqual(window.jobs[1].account.browser_otp, "123456")
        self.assertEqual(window.jobs[0].account.browser_otp, "")

    def test_restarts_only_ready_work_not_old_errors_or_completed_machines(self):
        items = [
            {"slot": 0, "state": "ERROR", "stage": "APP_INSTALLED"},
            {"slot": 1, "state": "DONE", "stage": "MENU_OPEN"},
            {"slot": 2, "state": "READY", "stage": "PROFILE_CONFIRMED"},
            {"slot": 3, "state": "STOPPED", "stage": "APP_INSTALLED"},
        ]
        self.assertEqual(_automatic_resume_slots(items), [2])
        self.assertEqual(_automatic_resume_slots(items, start_group_size=2), [2])

    def test_launch_keeps_queue_open_and_manual_override(self):
        window = Window.__new__(Window)
        window.running = False
        window.attach_in_progress = False
        window._previous_work_busy = Mock(return_value=False)
        window.registry = Mock()
        window.settings = AppSettings(start_group_size=2)
        window.jobs = {index: RunJob(index, 'batch', None) for index in range(3)}
        window._edited_locked_rows = set()
        window.phone_stop_after_step = {}
        window.cancel = threading.Event()
        window.run_button = Mock()
        window.settings_button = Mock()
        window.stop_button = Mock()
        window.reset_button = Mock()
        window._refresh_devices = Mock()
        window.run_note = Mock()
        window.events = queue.Queue()
        window.phone_serials = {}
        window.proxy_postal_prefixes = {}
        window.menu_opened_at = {}
        window.manual_slots = set()
        with patch('amazon_android.desktop.threading.Thread') as worker:
            window._launch([0, 1, 2])
            automatic = worker.call_args.kwargs['args'][1]
            self.assertIsNone(automatic['automatic_start_slots'])
            self.assertFalse(automatic['manual_override'])
            window.running = False
            window._launch([2], manual_override=True)
            manual = worker.call_args.kwargs['args'][1]
            self.assertTrue(manual['manual_override'])

    def test_attach_existing_q1_only_after_running_menu_check(self):
        window = Window.__new__(Window)
        window.attach_events = queue.Queue()
        account = AccountData("12025550123", "Example User", "Example456!",
                              "https://apifc.net/smsrecord?token=q1")
        with patch("amazon_android.desktop.profile_status", return_value={
                "state": "Running", "device_id": "device-q1"}) as status, \
             patch("amazon_android.desktop.open_adb_shell", return_value={
                 "serial": "127.0.0.1:5001"}) as shell, \
             patch("amazon_android.desktop.verify_menu_open") as menu, \
             patch("amazon_android.desktop.collapse_terminal_panel") as collapse:
            on_worker(window._probe_existing_profile, 0, account)
        self.assertEqual(window.attach_events.get_nowait(),
                         ("ready", account, "127.0.0.1:5001"))
        status.assert_called_once_with("q1")
        shell.assert_called_once_with("q1", "device-q1")
        self.assertEqual(menu.call_args.args[0].serial, "127.0.0.1:5001")
        collapse.assert_called_once_with("q1", "device-q1")

    def test_attach_existing_q1_stops_if_offline(self):
        window = Window.__new__(Window)
        window.attach_events = queue.Queue()
        account = AccountData("12025550123", "Example User", "Example456!",
                              "https://apifc.net/smsrecord?token=q1")
        with patch("amazon_android.desktop.profile_status", return_value={
                "state": "Offline", "device_id": "device-q1"}), \
             patch("amazon_android.desktop.open_adb_shell") as shell, \
             patch("amazon_android.desktop.verify_menu_open") as menu:
            on_worker(window._probe_existing_profile, 0, account)
        state, _, reason = window.attach_events.get_nowait()
        self.assertEqual(state, "error")
        self.assertIn("Offline", reason)
        shell.assert_not_called()
        menu.assert_not_called()

    def test_attach_q2_uses_q2_profile_and_its_own_serial(self):
        window = Window.__new__(Window)
        window.attach_events = queue.Queue()
        account = AccountData("12025550124", "Second User", "Example456!",
                              "https://apifc.net/smsrecord?token=q2")
        with patch("amazon_android.desktop.profile_status", return_value={
                "state": "Running", "device_id": "device-q2"}) as status, \
             patch("amazon_android.desktop.open_adb_shell", return_value={
                 "serial": "127.0.0.1:5002"}) as shell, \
             patch("amazon_android.desktop.verify_menu_open") as menu, \
             patch("amazon_android.desktop.collapse_terminal_panel") as collapse:
            on_worker(window._probe_existing_profile, 1, account)
        self.assertEqual(window.attach_events.get_nowait(),
                         ("ready", account, "127.0.0.1:5002"))
        status.assert_called_once_with("q2")
        shell.assert_called_once_with("q2", "device-q2")
        self.assertEqual(menu.call_args.args[1], "q2")
        collapse.assert_called_once_with("q2", "device-q2")

    def test_failed_menu_check_keeps_terminal_open_for_continue(self):
        from amazon_android.core import ToolError
        window = Window.__new__(Window)
        window.attach_events = queue.Queue()
        with patch("amazon_android.desktop.profile_status", return_value={
                "state": "Running", "device_id": "device-q1"}), \
             patch("amazon_android.desktop.open_adb_shell", return_value={
                 "serial": "127.0.0.1:5001"}), \
             patch("amazon_android.desktop.verify_menu_open", side_effect=ToolError("menu missing")), \
             patch("amazon_android.desktop.collapse_terminal_panel") as collapse:
            on_worker(window._probe_existing_profile, 0, None)
        collapse.assert_not_called()
        self.assertEqual(window.attach_events.get_nowait()[0], "error")

    def test_q2_menu_without_serial_reports_why_it_cannot_start(self):
        window = Window.__new__(Window)
        window.post_menu_step_factories = {1: lambda *_: ()}
        window.post_menu_sessions = {}
        window.cancel = threading.Event()
        window.events = queue.Queue()
        window.jobs = {1: RunJob(1, "batch", None, account=AccountData(
            "12025550124", "Second User", "Example456!",
            "https://apifc.net/smsrecord?token=q2"))}
        window.phone_serials = {}
        window._start_post_menu(1)
        index, message, state, name = window.events.get_nowait()
        self.assertEqual((index, state, name), (1, "post_paused", "q2"))
        self.assertIn("chưa nối ADB", message)

    def test_q2_menu_without_amazon_row_reports_missing_data(self):
        window = Window.__new__(Window)
        window.post_menu_step_factories = {1: lambda *_: ()}
        window.post_menu_sessions = {}
        window.cancel = threading.Event()
        window.events = queue.Queue()
        window.jobs = {1: RunJob(1, "batch", None)}
        window.phone_serials = {1: "127.0.0.1:5002"}
        window._start_post_menu(1)
        _, message, state, _ = window.events.get_nowait()
        self.assertEqual(state, "menu_only")
        self.assertIn("chưa có hàng Amazon", message)


if __name__ == "__main__":
    unittest.main()
