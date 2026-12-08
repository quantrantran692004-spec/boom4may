import threading
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from amazon_android.cloud import CloudPhone
from amazon_android.core import ToolError
from amazon_android.desktop import POST_MENU_STEP_FACTORIES, Window
from amazon_android.account_flow import FINAL_SMS_STEP, build_common_steps, resume_common_index
from amazon_android.post_menu import PostMenuSession, PostMenuStep, RegistrationState
from amazon_android.random_prefix import build_post_auth_steps
from amazon_android import random_prefix
from amazon_android.runner import AccountData, RunJob
from amazon_android.two_fa import totp_code


class TwoFactorTests(unittest.TestCase):
    def test_standard_totp_vectors_and_normalized_key(self):
        # RFC 6238 SHA-1 test key, reduced to six digits.
        key = "GEZDGNBV GY3TQOJQ GEZDGNBV GY3TQOJQ"
        for timestamp, expected in ((59, "287082"), (1111111109, "081804"),
                                    (1111111111, "050471"), (1234567890, "005924"),
                                    (2000000000, "279037")):
            self.assertEqual(totp_code(key.lower(), timestamp=timestamp), expected)
        with self.assertRaises(ToolError) as error:
            totp_code("not!a!key", timestamp=59)
        self.assertNotIn("not!a!key", str(error.exception))

    def test_checkpoint_follows_the_existing_last_step_on_each_phone(self):
        for index, factory in POST_MENU_STEP_FACTORIES.items():
            phone = CloudPhone(f"127.0.0.1:{5001 + index}")
            for mode, followup, preceding in (("create", "none", "b39 "),
                                             ("login", "none", "b22 "),
                                             ("login", "card_only", "b39 "),
                                             ("login", "address_and_card", "b39 ")):
                with self.subTest(phone=index, mode=mode, followup=followup):
                    state = RegistrationState(flow_mode=mode, login_followup=followup,
                                              two_fa_enabled=True)
                    steps = factory(phone, lambda _: None, registration=state)
                    start = next(i for i, step in enumerate(steps)
                                 if step.name.startswith("2FA 01 "))
                    self.assertTrue(steps[start - 1].name.startswith(preceding))
                    self.assertEqual(len(steps[start:]), 19)
        for mode in ("create", "login", "reg_by_web", "login_by_web", "change_us_from_start"):
            state = RegistrationState(flow_mode=mode, two_fa_enabled=False)
            self.assertFalse(any(step.name.startswith("2FA") for step in
                                 build_post_auth_steps(CloudPhone("127.0.0.1:5001"), state)))

    def test_shared_setup_extension_receives_the_phone_and_state_from_both_branches(self):
        for index in range(12):
            phone = CloudPhone(f"127.0.0.1:{5001 + index}")
            for mode in ("create", "login"):
                state = RegistrationState(flow_mode=mode, two_fa_enabled=True)
                probe = PostMenuStep("2FA thử điểm nối", lambda *_: None)
                with patch.object(random_prefix, "build_two_fa_setup_steps",
                                  return_value=(probe,)) as build:
                    steps = build_post_auth_steps(phone, state)
                build.assert_called_once_with(phone, state)
                self.assertIs(steps[-1], probe)
        for mode in ("reg_by_web", "login_by_web", "change_us_from_start"):
            state = RegistrationState(flow_mode=mode, two_fa_enabled=True)
            self.assertFalse(any(step.name.startswith("2FA") for step in
                                 build_post_auth_steps(CloudPhone("127.0.0.1:5001"), state)))

    def test_setup_failure_pauses_without_repeating_previous_step(self):
        for mode in ("create", "login"):
            state = RegistrationState(flow_mode=mode, two_fa_enabled=True)
            checkpoint = next(step for step in build_post_auth_steps(
                CloudPhone("127.0.0.1:5001"), state) if step.name.startswith("2FA 01 "))
            session = PostMenuSession("batch", 0, "q1", registration=state)
            job = RunJob(0, "batch", None, account=AccountData("1", "test", "", ""))
            events = []
            calls = []
            steps = (PostMenuStep(FINAL_SMS_STEP, lambda *_: calls.append("đã xác nhận")),
                     checkpoint)
            phone = CloudPhone("127.0.0.1:5001")

            def reconcile(current, active_job, deadline, stop):
                target = resume_common_index(phone, steps, current, deadline, stop,
                                             state, active_job)
                return target, steps

            with patch("amazon_android.two_fa_setup_flow._read", side_effect=ToolError("lỗi đọc")):
                for _ in range(2):
                    session.run(job, steps, lambda *event: events.append(event), threading.Event(),
                                reconcile=reconcile)
                    self.assertEqual((session.state, session.next_step), ("PAUSED", 1))
                    self.assertIn("lỗi đọc", session.last_error)
            self.assertEqual(calls, ["đã xác nhận"])

    def test_existing_login_secret_does_not_enter_new_setup(self):
        state = RegistrationState(flow_mode="login", two_fa_enabled=True)
        checkpoint = tuple(step for step in build_post_auth_steps(
            CloudPhone("127.0.0.1:5001"), state) if step.name.startswith("2FA "))
        session = PostMenuSession("batch", 0, "q1", registration=state)
        account = AccountData("1", "test", "", "", two_fa="JBSWY3DPEHPK3PXP")
        session.run(RunJob(0, "batch", None, account=account), checkpoint,
                    lambda *_: None, threading.Event())
        self.assertEqual(session.state, "DONE")

    def test_login_with_key_pauses_after_sms_input_and_resume_keeps_position(self):
        phone = CloudPhone("127.0.0.1:5001")
        for index in range(12):
            state = RegistrationState(flow_mode="login", two_fa_enabled=True)
            built = build_common_steps(phone, lambda _: None, registration=state)
            position = next(i for i, step in enumerate(built) if step.name == "b11 nhập OTP")
            self.assertEqual([step.name for step in built[position:position + 3]],
                             ["b11 nhập OTP", "2FA · chờ sau OTP", FINAL_SMS_STEP])
            calls = []
            steps = (PostMenuStep("b11 nhập OTP", lambda *_: calls.append("nhập OTP")),
                     built[position + 1],
                     PostMenuStep(FINAL_SMS_STEP, lambda *_: calls.append("xác nhận")))
            account = AccountData("1", "test", "", "", two_fa="JBSWY3DPEHPK3PXP")
            session = PostMenuSession("batch", index, f"q{index + 1}", registration=state)
            job = RunJob(index, "batch", None, account=account)
            def reconcile(current, active_job, deadline, stop):
                return (resume_common_index(phone, steps, current, deadline, stop, state, active_job), steps)
            for _ in range(2):
                session.run(job, steps, lambda *_: None, threading.Event(), reconcile=reconcile)
                self.assertEqual((session.state, session.next_step), ("PAUSED", 1))
            self.assertEqual(calls, ["nhập OTP"])

    def test_login_without_key_passes_sms_checkpoint(self):
        state = RegistrationState(flow_mode="login", two_fa_enabled=True)
        steps = build_common_steps(CloudPhone("127.0.0.1:5001"), lambda _: None,
                                   registration=state)
        checkpoint = next(step for step in steps if step.name == "2FA · chờ sau OTP")
        session = PostMenuSession("batch", 0, "q1", registration=state)
        session.run(RunJob(0, "batch", None, account=AccountData("1", "test", "", "")),
                    (checkpoint,), lambda *_: None, threading.Event())
        self.assertEqual(session.state, "DONE")

    def test_display_uses_selected_machine_and_updates_when_code_expires(self):
        window = Window.__new__(Window)
        label = Mock()
        window.two_fa_code_label = label
        keys = ["GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ", "JBSWY3DPEHPK3PXP", "bad!"]
        window.values = [{"two_fa": SimpleNamespace(get=lambda value=key: value)} for key in keys]
        window.selected = 0
        with patch("amazon_android.two_fa.time.time", return_value=59):
            window._refresh_two_fa_detail()
        label.configure.assert_called_with(text="Mã 2FA hiện tại: 287082")
        with patch("amazon_android.two_fa.time.time", return_value=60):
            window._refresh_two_fa_detail()
        label.configure.assert_called_with(text=f"Mã 2FA hiện tại: {totp_code(keys[0], timestamp=60)}")
        window.selected = 1
        with patch("amazon_android.two_fa.time.time", return_value=60):
            window._refresh_two_fa_detail()
        label.configure.assert_called_with(text=f"Mã 2FA hiện tại: {totp_code(keys[1], timestamp=60)}")
        window.selected = 2
        window._refresh_two_fa_detail()
        label.configure.assert_called_with(text="Khóa 2FA không hợp lệ")
