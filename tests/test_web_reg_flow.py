import threading
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from amazon_android.cloud import CloudPhone
from amazon_android.core import ToolError
from amazon_android.post_menu import (AttemptDeadline, PostMenuSession, PostMenuStep,
                                      RegistrationState, type_characters)
from amazon_android.runner import AccountData, RunJob
from amazon_android.web_reg_flow import (
    WebStepBlocked, _page, build_web_reg_steps, resume_web_index,
)


def node(text, y, *, kind="android.widget.TextView"):
    return {"text": text, "class": kind,
            "bounds": f"[20,{y}][370,{y + 38}]", "visible-to-user": "true"}


def phone_page(value=""):
    return [node("Welcome to Amazon", 130), node("Enter mobile number or email", 188),
            node(value, 232, kind="android.widget.EditText"), node("Continue", 310)]


def name_page(value=""):
    return [node("Create account", 110), node("First and last name", 197),
            node(value, 235, kind="android.widget.EditText"), node("Continue", 410)]


def otp_page(value=""):
    return [node("Verify mobile number", 35), node("Enter security code", 132),
            node(value, 170, kind="android.widget.EditText"),
            node("Create your Amazon account", 225)]


def amazon_home():
    return [node("https://www.amazon.com/", 35), node("Sign in ›", 150),
            node("Search Amazon", 215)]


class WebRegFlowTests(unittest.TestCase):
    def setUp(self):
        self.phone = CloudPhone("127.0.0.1:5001")
        self.state = RegistrationState(flow_mode="reg_by_web")
        self.stop = threading.Event()
        self.job = RunJob(0, "batch", None,
                          account=AccountData("12025550123", "Example User", "",
                                              "https://apifc.net/smsrecord?token=synthetic"))
        self.steps = build_web_reg_steps(self.phone, self.state)

    def test_live_form_classifies_step_after_manual_action(self):
        self.assertEqual(_page(phone_page()), "PHONE")
        self.assertEqual(_page(phone_page("2025550123")), "PHONE_FILLED")
        self.assertEqual(_page(name_page()), "NAME")
        self.assertEqual(_page(name_page("Example User")), "NAME_FILLED")
        self.assertEqual(_page(otp_page()), "OTP")
        self.assertEqual(_page(otp_page("123456")), "OTP_FILLED")
        with patch("amazon_android.web_reg_flow._visual", return_value=otp_page("123456")):
            self.assertEqual(resume_web_index(self.phone, self.stop, self.state), 10)

    def test_name_input_replaces_ocr_prefix_once_and_reuses_sent_marker(self):
        partial = name_page("Example")
        partial[2]["vision"] = "true"
        with patch("amazon_android.web_reg_flow._wait_page", return_value=partial), \
             patch("amazon_android.web_reg_flow._tap") as tap, \
             patch("amazon_android.web_reg_flow._clear_name_input") as clear, \
             patch("amazon_android.web_reg_flow.type_characters") as typed, \
             patch.object(self.stop, "wait", return_value=False):
            self.steps[7].action(self.job, AttemptDeadline(90), self.stop)
            self.steps[7].action(self.job, AttemptDeadline(90), self.stop)
        typed.assert_called_once()
        self.assertEqual(typed.call_args.args[1], "Example User")
        clear.assert_called_once()
        tap.assert_called_once()

    def test_name_form_is_recognized_without_create_heading(self):
        self.assertEqual(_page(name_page("Example User")[1:]), "NAME_FILLED")

    def test_b5_taps_continue_then_proceed_on_intermediate_screen(self):
        intermediate = [node("Looks like you're new to Amazon", 110),
                        node("Proceed to create an account", 215)]
        with patch("amazon_android.web_reg_flow._wait_page",
                   side_effect=[phone_page("2025550123"), intermediate, name_page()]), \
             patch("amazon_android.web_reg_flow._tap") as tap:
            self.steps[6].action(self.job, AttemptDeadline(90), self.stop)
        self.assertEqual(tap.call_count, 2)
        self.assertEqual(tap.call_args_list[0].args[1]["text"], "Continue")
        self.assertEqual(tap.call_args_list[1].args[1]["text"],
                         "Proceed to create an account")

    def test_b1_ocr_label_taps_browser_icon_above_it(self):
        browser = node("Browser", 836)
        browser.update({"vision": "true", "_screen_width": 451})
        home = [node("Play Store", 836), browser]
        with patch("amazon_android.web_reg_flow._snapshot", return_value=home), \
             patch("amazon_android.web_reg_flow._wait_page"), \
             patch("amazon_android.web_reg_flow.cloud_adb") as adb:
            self.steps[0].action(self.job, AttemptDeadline(90), self.stop)
        self.assertEqual(adb.call_args.args[-2:], ("195", "800"))

    def test_b2_finishes_after_enter_without_waiting_for_page_classifier(self):
        browser = [node("https://www.google.com/", 35,
                        kind="android.widget.EditText")]
        with patch("amazon_android.web_reg_flow._visual", return_value=browser), \
             patch("amazon_android.web_reg_flow._tap"), \
             patch("amazon_android.web_reg_flow.type_characters"), \
             patch("amazon_android.web_reg_flow.cloud_adb") as adb, \
             patch("amazon_android.web_reg_flow._wait_page") as wait_page:
            self.steps[1].action(self.job, AttemptDeadline(90), self.stop)
        wait_page.assert_not_called()
        self.assertEqual(adb.call_args.args[-1], "KEYCODE_ENTER")

    def test_b2_uses_top_url_not_google_sign_in_email_field(self):
        browser = [node("https://accounts.google.com/v3/signin/iden", 18),
                   node("Email or phone", 310, kind="android.widget.EditText"),
                   node("Sign in", 171)]
        with patch("amazon_android.web_reg_flow._visual", return_value=browser), \
             patch("amazon_android.web_reg_flow._tap") as tap, \
             patch("amazon_android.web_reg_flow.type_characters") as typing, \
             patch("amazon_android.web_reg_flow.cloud_adb"):
            self.steps[1].action(self.job, AttemptDeadline(90), self.stop)
        self.assertIn("accounts.google.com", tap.call_args.args[1]["text"])
        self.assertEqual(typing.call_args.args[1], "amazon.com")

    def test_b2_selects_entire_address_before_typing(self):
        browser = [node("https://accounts.google.com/v3/signin/iden", 18)]
        cleared = [node("Search or type URL", 18,
                        kind="android.widget.EditText")]
        with patch("amazon_android.web_reg_flow._visual",
                   side_effect=[browser, cleared]), \
             patch("amazon_android.web_reg_flow._tap"), \
             patch("amazon_android.web_reg_flow.type_characters"), \
             patch("amazon_android.web_reg_flow.cloud_adb",
                   return_value=SimpleNamespace(returncode=0)) as adb:
            self.steps[1].action(self.job, AttemptDeadline(90), self.stop)
        self.assertEqual(adb.call_args_list[0].args[2:],
                         ("input", "keycombination", "CTRL_LEFT", "A"))
        self.assertFalse(any("input_text" in call.kwargs for call in adb.call_args_list))

    def test_b2_clears_long_url_when_select_all_is_unsupported(self):
        browser = [node("https://accounts.google.com/v3/signin/iden", 18)]
        with patch("amazon_android.web_reg_flow._visual", return_value=browser), \
             patch("amazon_android.web_reg_flow._tap"), \
             patch("amazon_android.web_reg_flow.type_characters"), \
             patch("amazon_android.web_reg_flow.cloud_adb",
                   side_effect=[SimpleNamespace(returncode=1),
                                SimpleNamespace(returncode=0),
                                SimpleNamespace(returncode=0)]) as adb:
            self.steps[1].action(self.job, AttemptDeadline(90), self.stop)
        self.assertGreaterEqual(adb.call_args_list[1].kwargs["input_text"].count(
            "KEYCODE_DEL"), 256)

    def test_b3_never_taps_google_sign_in_when_url_only_says_amazon(self):
        pending = [node("amazon.com", 18), node("Google", 80),
                   node("Sign in", 171)]
        with patch("amazon_android.web_reg_flow._snapshot", return_value=pending), \
             patch("amazon_android.web_reg_flow._visual", return_value=pending), \
             patch("amazon_android.web_reg_flow.time.monotonic",
                   side_effect=[0, 1, 51]), \
             patch("amazon_android.web_reg_flow._tap") as tap:
            with self.assertRaises(WebStepBlocked):
                self.steps[4].action(self.job, AttemptDeadline(90), self.stop)
        tap.assert_not_called()

    def test_b3_taps_visible_amazon_sign_in_without_next_page_condition(self):
        browser = [node("https://www.google.com/", 35)]
        with patch("amazon_android.web_reg_flow._snapshot", return_value=browser), \
             patch("amazon_android.web_reg_flow._visual", return_value=amazon_home()), \
             patch("amazon_android.web_reg_flow._tap") as tap, \
             patch("amazon_android.web_reg_flow._wait_page") as wait_page:
            self.steps[4].action(self.job, AttemptDeadline(90), self.stop)
        self.assertEqual(tap.call_args.args[1]["text"], "Sign in ›")
        wait_page.assert_not_called()

    def test_b3_waits_for_amazon_screenshot_even_if_native_tree_is_stale(self):
        google = [node("https://www.google.com/", 35),
                  node("Google", 170), node("Sign in", 135)]
        with patch("amazon_android.web_reg_flow._snapshot",
                   return_value=amazon_home()) as native, \
             patch("amazon_android.web_reg_flow._visual",
                   side_effect=[google, amazon_home()]) as capture, \
             patch.object(self.stop, "wait", return_value=False), \
             patch("amazon_android.web_reg_flow._tap") as tap:
            self.steps[4].action(self.job, AttemptDeadline(90), self.stop)
        native.assert_not_called()
        self.assertEqual(capture.call_count, 2)
        self.assertEqual(tap.call_args.args[1]["text"], "Sign in ›")

    def test_b3_recaptures_after_transient_screenshot_failure(self):
        with patch("amazon_android.web_reg_flow._visual",
                   side_effect=[ToolError("temporary"), amazon_home()]) as capture, \
             patch.object(self.stop, "wait", return_value=False), \
             patch("amazon_android.web_reg_flow._tap") as tap:
            self.steps[4].action(self.job, AttemptDeadline(90), self.stop)
        self.assertEqual(capture.call_count, 2)
        tap.assert_called_once()

    def test_b7_hides_keyboard_then_recaptures_continue(self):
        keyboard = name_page("Example User") + [node("?123", 850)]
        visible = name_page("Example User")
        with patch("amazon_android.web_reg_flow._wait_page",
                   return_value=name_page("Example User")) as wait_page, \
             patch("amazon_android.web_reg_flow._visual",
                   side_effect=[keyboard, visible]), \
             patch("amazon_android.web_reg_flow._snapshot", return_value=visible), \
             patch("amazon_android.web_reg_flow.cloud_adb") as adb, \
             patch("amazon_android.web_reg_flow._tap") as tap:
            self.steps[8].action(self.job, AttemptDeadline(90), self.stop)
        self.assertEqual(adb.call_args.args[-1], "KEYCODE_BACK")
        self.assertEqual(tap.call_args.args[1]["text"], "Continue")
        wait_page.assert_called_once()
        self.assertIsNotNone(self.state.web_sms_requested_at)

    def test_b8_focuses_otp_field_before_reading_code(self):
        actions = []
        with patch("amazon_android.web_reg_flow._wait_page", return_value=otp_page()), \
             patch("amazon_android.web_reg_flow._snapshot", return_value=otp_page()), \
             patch("amazon_android.web_reg_flow._tap",
                   side_effect=lambda *_: actions.append("focus")), \
             patch("amazon_android.web_reg_flow.wait_for_new_otp",
                   side_effect=lambda *_args, **_kwargs: actions.append("read") or "123456"), \
             patch("amazon_android.web_reg_flow._type_field",
                   side_effect=lambda *_args: actions.append("type")):
            self.steps[9].action(self.job, AttemptDeadline(90), self.stop)
        self.assertEqual(actions, ["focus", "read", "type"])

    def test_page_wait_recaptures_screen_when_native_tree_is_stale(self):
        from amazon_android.web_reg_flow import _wait_page
        with patch("amazon_android.web_reg_flow._snapshot",
                   return_value=[node("https://www.google.com/", 35)]), \
             patch("amazon_android.web_reg_flow._visual", return_value=otp_page()):
            self.assertEqual(_page(_wait_page(self.phone, self.stop, {"OTP"},
                                               "OTP", seconds=1)), "OTP")

    def test_missing_button_gets_second_screenshot_before_pause(self):
        from amazon_android.web_reg_flow import _target
        with patch("amazon_android.web_reg_flow._visual",
                   side_effect=[[], [node("Continue", 410)]]) as capture:
            self.assertEqual(_target(self.phone, [], self.stop, "Continue")["text"],
                             "Continue")
        self.assertEqual(capture.call_count, 2)

    def test_continue_uses_visible_amazon_page_when_native_tree_lags(self):
        with patch("amazon_android.web_reg_flow._snapshot",
                   return_value=[node("https://www.google.com/", 35)]), \
             patch("amazon_android.web_reg_flow._visual", return_value=amazon_home()):
            self.assertEqual(resume_web_index(self.phone, self.stop, self.state), 2)

    def test_b9_taps_yellow_button_without_post_submit_screen_condition(self):
        with patch("amazon_android.web_reg_flow._wait_page", return_value=otp_page("123456")), \
             patch("amazon_android.web_reg_flow._tap") as tap:
            self.steps[10].action(self.job, AttemptDeadline(90), self.stop)
            self.steps[10].action(self.job, AttemptDeadline(90), self.stop)
        self.assertEqual(tap.call_count, 1)
        self.assertEqual(tap.call_args.args[1]["text"], "Create your Amazon account")
        self.assertTrue(self.state.web_create_sent)

    def test_b9_uncertain_tap_does_not_send_create_again_on_continue(self):
        with patch("amazon_android.web_reg_flow._wait_page", return_value=otp_page("123456")), \
             patch("amazon_android.web_reg_flow._tap", side_effect=ToolError("ADB timeout")) as tap:
            with self.assertRaises(WebStepBlocked):
                self.steps[10].action(self.job, AttemptDeadline(90), self.stop)
        self.assertTrue(self.state.web_create_sent)
        with patch("amazon_android.web_reg_flow._visual", return_value=amazon_home()):
            self.assertEqual(resume_web_index(self.phone, self.stop, self.state), 11)
        self.assertEqual(tap.call_count, 1)

    def test_missing_account_pauses_instead_of_entering_another_row(self):
        empty = RunJob(0, "batch", None)
        with self.assertRaises(WebStepBlocked):
            self.steps[5].action(empty, AttemptDeadline(90), self.stop)

    def test_character_input_waits_between_keys(self):
        stop = Mock(is_set=Mock(return_value=False), wait=Mock(return_value=False))
        with patch("amazon_android.post_menu.cloud_adb",
                   return_value=SimpleNamespace(returncode=0)) as adb:
            type_characters(self.phone, "abc", AttemptDeadline(10), stop,
                            key_delay=0.16)
        self.assertEqual(adb.call_count, 3)
        self.assertEqual(stop.wait.call_count, 2)
        stop.wait.assert_any_call(0.16)

    def test_continue_can_advance_to_live_otp_step(self):
        session = PostMenuSession("batch", 0, "q1", next_step=0, state="PAUSED",
                                  registration=self.state)
        steps = tuple(PostMenuStep(f"b{i} example", lambda *_: None)
                      for i in range(1, 10))
        events = []
        session.run(self.job, steps, lambda *event: events.append(event), self.stop,
                    reconcile=lambda *_: (8, steps))
        self.assertEqual(session.state, "DONE")
        self.assertEqual(session.next_step, 9)


if __name__ == "__main__":
    unittest.main()
