"""Adding machines to the current batch after its first launch."""
import threading
import unittest
from unittest.mock import Mock, patch

from amazon_android.batch_state import BatchDraft
from amazon_android.desktop import Window
from amazon_android.proxy_reserve import ProxyReserve
from amazon_android.runner import AccountData, RunJob
from amazon_android.settings import AppSettings
from amazon_android.swarmote_desktop import ProxyConfig


class Value:
    def __init__(self, value=""):
        self.value = value

    def get(self):
        return self.value

    def set(self, value):
        self.value = value


class IncrementalBatchTests(unittest.TestCase):
    @staticmethod
    def proxy(index):
        return f"proxy{index}.example:1001:user:pass{index}"

    @staticmethod
    def account(index, *, token=None, name=None):
        return (f"12025550{index:03d}\tPass{index}!\t{name or f'Person {index}'}\t"
                f"https://apifc.net/smsrecord?token={token or f'fake{index}'}")

    def window(self):
        window = Window.__new__(Window)
        window.draft = BatchDraft(proxy_count=1, account_count=1, locked=True)
        window.settings = AppSettings(start_group_size=2)
        window.run_flow_mode = "create"
        window.count = Value("4")
        window.selected = 1
        keys = ("host", "port", "username", "proxy_password", "phone",
                "amazon_password", "full_name", "card", "otp_url", "two_fa", "profile_name")
        window.values = [{key: Value() for key in keys} for _ in range(12)]
        for index, row in enumerate(window.values):
            row["profile_name"].set(f"q{index + 1}")
        first_proxy = ProxyConfig("socks5", "proxy0.example", 1001, "user", "pass0")
        first_account = AccountData("12025550000", "Person 0", "Pass0!",
                                    "https://apifc.net/smsrecord?token=fake0")
        for key, value in (("host", first_proxy.host), ("port", str(first_proxy.port)),
                           ("username", first_proxy.username),
                           ("proxy_password", first_proxy.password),
                           ("phone", first_account.phone),
                           ("amazon_password", first_account.password),
                           ("full_name", first_account.full_name),
                           ("otp_url", first_account.otp_url)):
            window.values[0][key].set(value)
        window.jobs = {0: RunJob(0, window.draft.batch_id, first_proxy,
                                 account=first_account)}
        window.registry = Mock()
        window.registry.get.return_value = {"flow_mode": "create"}
        window.proxy_reserve = ProxyReserve(window.draft.batch_id)
        window.otp_status = ["Chưa yêu cầu mã"] * 12
        window.otp_codes = [""] * 12
        window.bulk_boxes = {kind: Mock() for kind in ("proxy", "spare", "account")}
        window.bulk_feedback = {kind: Mock() for kind in ("proxy", "spare", "account")}
        window.proxy_line = Mock()
        window.single_account_line = Mock()
        window.run_note = Mock()
        window.root = Mock()
        window._refresh_devices = Mock()
        window._refresh_otp_detail = Mock()
        window._maybe_show_preview = Mock()
        window._edited_locked_rows = set()
        window._pending_retries = set()
        window.status = [("Chưa chạy", "idle") for _ in range(12)]
        window.phone_serials = {}
        window.post_menu_sessions = {}
        window.post_menu_workers = {}
        window.preparation_retry_workers = {}
        window.cancel = threading.Event()
        window.running = False
        window.attach_in_progress = False
        window.batch_worker = None
        window.attach_worker = None
        window._previous_work_busy = Mock(return_value=False)
        return window

    def test_cumulative_paste_keeps_started_job_and_adds_free_slots(self):
        window = self.window()
        old_job = window.jobs[0]
        window.running = True
        window._apply_bulk_text("proxy", "\n".join(self.proxy(i) for i in range(3)))
        window._apply_bulk_text("account", "\n".join((
            self.account(0, name="Changed running name"),
            self.account(1), self.account(2))))

        self.assertIs(window.jobs[0], old_job)
        self.assertEqual(window.values[0]["full_name"].get(), "Person 0")
        self.assertEqual([window.values[i]["host"].get() for i in range(3)],
                         [f"proxy{i}.example" for i in range(3)])
        self.assertEqual([window.values[i]["phone"].get() for i in range(3)],
                         [f"12025550{i:03d}" for i in range(3)])
        self.assertEqual(window.count.get(), "4")
        self.assertEqual((window.draft.proxy_count, window.draft.account_count), (3, 3))

    def test_morelogin_bulk_account_goes_to_waiting_phone_not_next_free_phone(self):
        from dataclasses import replace
        window = self.window()
        window.settings = AppSettings(morelogin_enabled=True)
        window.jobs[0] = replace(window.jobs[0], account=None)
        for key in ('phone', 'amazon_password', 'full_name', 'card', 'otp_url', 'two_fa'):
            window.values[0][key].set('')
        window.selected = 0
        window.status[0] = ('Chờ thông tin Amazon', 'morelogin_needs_account')
        window._apply_bulk_text('account', self.account(1))
        self.assertEqual(window.values[0]['phone'].get(), '12025550001')
        self.assertEqual(window.values[1]['phone'].get(), '')
        self.assertIn(0, window._edited_locked_rows)
        window._sync_edited_locked_row(0)
        self.assertEqual(window.jobs[0].account.phone, '12025550001')
        self.assertNotIn(0, window._edited_locked_rows)

    def test_selected_unstarted_slot_accepts_replacement_without_dirty_job(self):
        window = self.window()
        window.selected = 2
        self.assertTrue(window._can_edit_locked_row(2))
        self.assertTrue(window._can_edit_account_row(2))
        window._accept_proxy_text(self.proxy(2))
        window._accept_proxy_text("replacement.example:1002:user:newpass")
        window.single_account_line.get.return_value = self.account(2)
        window._apply_single_account_line()
        window.single_account_line.get.return_value = self.account(2, token="changed")
        window._apply_single_account_line()

        self.assertEqual(window.values[2]["host"].get(), "replacement.example")
        self.assertEqual(window.values[2]["otp_url"].get(),
                         "https://apifc.net/smsrecord?token=changed")
        self.assertEqual(window._edited_locked_rows, set())
        self.assertEqual(set(window.jobs), {0})

    def test_optional_two_fa_from_single_paste_is_snapshotted_per_machine(self):
        window = self.window()
        for index in (1, 2):
            window.selected = index
            window._accept_proxy_text(self.proxy(index))
            window.single_account_line.get.return_value = self.account(index) + (
                "\tSECRET234" if index == 1 else "")
            window._apply_single_account_line()
        ready, _ = window._ready_new_jobs()
        self.assertEqual(ready[1].account.two_fa, "SECRET234")
        self.assertEqual(ready[2].account.two_fa, "")
        window.selected = 1
        window.single_account_line.get.return_value = self.account(1)
        window._apply_single_account_line()
        self.assertEqual(window.values[1]["two_fa"].get(), "SECRET234")
        window.single_account_line.get.return_value = self.account(3)
        window._apply_single_account_line()
        self.assertEqual(window.values[1]["two_fa"].get(), "")

    def test_partial_future_row_does_not_block_ready_new_rows(self):
        window = self.window()
        for index in (1, 3):
            window.selected = index
            window._accept_proxy_text(self.proxy(index))
            window.single_account_line.get.return_value = self.account(index)
            window._apply_single_account_line()
        window.selected = 2
        window._accept_proxy_text(self.proxy(2))

        ready, issue = window._ready_new_jobs()
        self.assertEqual(list(ready), [1, 3])
        self.assertIn("Máy 3", issue)
        with patch.object(window, "_launch") as launch:
            window._start()
        launch.assert_called_once_with([1, 3])

    def test_launch_adds_only_new_snapshots_with_automatic_limit(self):
        window = self.window()
        old_job = window.jobs[0]
        window.selected = 1
        window._accept_proxy_text(self.proxy(1))
        window.single_account_line.get.return_value = self.account(1)
        window._apply_single_account_line()
        window.settings = AppSettings(start_group_size=2, account_flow_mode="login")
        window._set_editing = Mock()
        window.run_button = Mock()
        window.settings_button = Mock()
        window.stop_button = Mock()
        window.reset_button = Mock()
        window.phone_stop_after_step = {}
        window.events = Mock()
        window.proxy_events = Mock()
        window.phone_serials = {}
        window.proxy_postal_prefixes = {}
        window.menu_opened_at = {}
        window.manual_slots = set()
        window.post_menu_workers = {0: Mock(is_alive=Mock(return_value=True))}
        with patch("amazon_android.desktop.threading.Thread") as thread:
            window._start()

        sent_jobs, context = thread.call_args.kwargs["args"]
        self.assertEqual([job.index for job in sent_jobs], [1])
        self.assertEqual(context["group"], 2)
        self.assertFalse(context["manual_override"])
        self.assertEqual(context["mode"], "create")
        self.assertIs(window.jobs[0], old_job)
        thread.return_value.start.assert_called_once()

    def test_global_stop_waits_for_old_workers_before_clearing_cancel(self):
        window = self.window()
        window.selected = 1
        window._accept_proxy_text(self.proxy(1))
        window.single_account_line.get.return_value = self.account(1)
        window._apply_single_account_line()
        window.cancel.set()
        window.post_menu_workers = {0: Mock(is_alive=Mock(return_value=True))}
        with patch("amazon_android.desktop.threading.Thread") as thread:
            window._start()

        thread.assert_not_called()
        self.assertTrue(window.cancel.is_set())
        self.assertEqual(set(window.jobs), {0})

    def test_updated_pending_token_does_not_reserve_its_old_value(self):
        window = self.window()
        window._apply_bulk_text("account", self.account(1, token="old"))
        window._apply_bulk_text("account", "\n".join((
            self.account(1, token="new"),
            self.account(2, token="old"))))

        self.assertEqual(window.values[1]["otp_url"].get(),
                         "https://apifc.net/smsrecord?token=new")
        self.assertEqual(window.values[2]["otp_url"].get(),
                         "https://apifc.net/smsrecord?token=old")


if __name__ == "__main__":
    unittest.main()
