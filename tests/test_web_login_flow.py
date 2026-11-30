import threading
import unittest
from unittest.mock import patch

from amazon_android.cloud import CloudPhone
from amazon_android.core import ToolError
from amazon_android.post_menu import AttemptDeadline, RegistrationState
from amazon_android.runner import AccountData, RunJob
from amazon_android.settings import LOGIN_BY_WEB
from amazon_android.web_reg_flow import WebStepBlocked, build_web_reg_steps, resume_web_index
from test_web_reg_flow import node, phone_page, otp_page, amazon_home


class WebLoginFlowTests(unittest.TestCase):
    def setUp(self):
        self.phone = CloudPhone("127.0.0.1:5001")
        self.state = RegistrationState(flow_mode=LOGIN_BY_WEB)
        self.stop = threading.Event()
        self.job = RunJob(0, "batch", None, account=AccountData(
            "12025550123", "", "", "https://apifc.net/smsrecord?token=synthetic"))
        self.steps = build_web_reg_steps(self.phone, self.state)

    def test_login_has_direct_phone_otp_and_shared_post_auth_steps(self):
        self.assertEqual([step.name.split()[0] for step in self.steps],
                         ["b1", "b2", "b2a", "b2b", "b3", "b4", "b5", "b8", "b9",
                          "b9a", "b10", "b11", "b12", "b13", "b14", "b15", "b16", "b17"])

    def test_phone_continue_waits_for_otp_without_create_proceed(self):
        with patch("amazon_android.web_reg_flow._wait_page",
                   side_effect=[phone_page("2025550123"), otp_page()]), \
             patch("amazon_android.web_reg_flow._tap") as tap:
            self.steps[6].action(self.job, AttemptDeadline(90), self.stop)
        self.assertEqual([call.args[1]["text"] for call in tap.call_args_list], ["Continue"])
        self.assertIsNotNone(self.state.web_sms_requested_at)

    def test_uncertain_phone_continue_is_not_sent_twice(self):
        with patch("amazon_android.web_reg_flow._wait_page",
                   return_value=phone_page("2025550123")), \
             patch("amazon_android.web_reg_flow._tap",
                   side_effect=ToolError("ADB timeout")):
            with self.assertRaises(WebStepBlocked):
                self.steps[6].action(self.job, AttemptDeadline(90), self.stop)
        self.assertIsNotNone(self.state.web_sms_requested_at)
        with patch("amazon_android.web_reg_flow._wait_page", return_value=otp_page()), \
             patch("amazon_android.web_reg_flow._tap") as tap:
            self.steps[6].action(self.job, AttemptDeadline(90), self.stop)
        tap.assert_not_called()

    def test_login_accepts_phone_and_otp_url_without_name(self):
        with patch("amazon_android.web_reg_flow._wait_page",
                   return_value=phone_page()), \
             patch("amazon_android.web_reg_flow._type_field") as enter:
            self.steps[5].action(self.job, AttemptDeadline(90), self.stop)
        enter.assert_called_once()

    def test_resume_from_otp_skips_phone_continue(self):
        with patch("amazon_android.web_reg_flow._visual", return_value=otp_page()):
            self.assertEqual(resume_web_index(self.phone, self.stop, self.state), 7)

    def test_login_submits_otp_once_then_resumes_post_auth(self):
        login_otp = [node("Verify mobile number", 35),
                     node("Enter security code", 132),
                     node("123456", 170, kind="android.widget.EditText"),
                     node("Sign in", 225)]
        with patch("amazon_android.web_reg_flow._wait_page", return_value=login_otp), \
             patch("amazon_android.web_reg_flow._tap") as tap:
            self.steps[8].action(self.job, AttemptDeadline(90), self.stop)
            self.steps[8].action(self.job, AttemptDeadline(90), self.stop)
        self.assertEqual(tap.call_count, 1)
        self.assertEqual(tap.call_args.args[1]["text"], "Sign in")
        with patch("amazon_android.web_reg_flow._visual", return_value=amazon_home()):
            self.assertEqual(resume_web_index(self.phone, self.stop, self.state), 9)

    def test_login_can_submit_code_masked_after_b8_entered_it(self):
        self.state.code = "123456"
        masked = [node("Verify mobile number", 35),
                  node("Enter security code", 132),
                  node("••••••", 170, kind="android.widget.EditText"),
                  node("Sign in", 225)]
        with patch("amazon_android.web_reg_flow._wait_page", return_value=masked), \
             patch("amazon_android.web_reg_flow._visual", return_value=masked), \
             patch("amazon_android.web_reg_flow._tap") as tap:
            self.steps[8].action(self.job, AttemptDeadline(90), self.stop)
        tap.assert_called_once()


if __name__ == "__main__":
    unittest.main()
