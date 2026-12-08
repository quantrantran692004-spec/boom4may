import unittest
from io import BytesIO
from unittest.mock import MagicMock, patch

from amazon_android.core import ToolError
from amazon_android.otp import extract_otp, read_otp, validate_otp_url, wait_for_new_otp


class OtpTests(unittest.TestCase):
    def test_extracts_single_code_without_requiring_amazon_wording(self):
        self.assertEqual(extract_otp(
            "yes|Amazon: 354670 is your sign-in code. For your security, don't share it."
        ), "354670")
        self.assertIsNone(extract_otp("no|Waiting for SMS 123456"))
        self.assertEqual(extract_otp("yes|Verification code: 123456"), "123456")
        self.assertEqual(extract_otp(
            "Amazon: 123456 is your sign-in code. For your security, don't share it. "
            "Amazon will never contact you to ask for this code."), "123456")
        self.assertEqual(extract_otp("123456"), "123456")
        self.assertIsNone(extract_otp("yes|Waiting for code"))
        self.assertIsNone(extract_otp("Checking your browser 123456"))
        with self.assertRaises(ToolError):
            extract_otp("yes|Codes 123456 and 654321")
        with self.assertRaises(ToolError):
            extract_otp("Amazon: codes 123456 and 654321")

    def test_url_validation_accepts_public_sms_hosts_and_rejects_unsafe_urls(self):
        for url in (
            "https://apifc.net/smsrecord?token=test",
            "https://api1997.com/smsrecord?token=test",
            "https://future-sms.provider.org/smsrecord?token=test",
            "https://another-provider.com/smsrecord?token=test",
            "https://sms.example?token=synthetic",
            "https://other-provider.example/other?key=synthetic",
            "http://other-provider.example/code",
            "https://other-provider.example:8443/code#latest",
        ):
            with self.subTest(url=url):
                self.assertEqual(validate_otp_url(url), url)
        for url in (
            "https://localhost/smsrecord?token=test",
            "https://127.0.0.1/smsrecord?token=test",
            "https://10.0.0.1/smsrecord?token=test",
            "https://[::1]/smsrecord?token=test",
            "https://device.local/smsrecord?token=test",
            "https://user@future-sms.provider.org/smsrecord?token=test",
        ):
            with self.subTest(url=url), self.assertRaises(ToolError):
                validate_otp_url(url)

    def test_extracts_codes_from_provider_formats_and_rejects_unrelated_numbers(self):
        for body in (
            "SMS received\nAmazon: 123456 is your sign-in code.",
            "Your verification code is 123456.",
            "123456 is your one-time password.",
            ' {"status":"success", "otp":"123456"} ',
            '{"message":"Your login code is 123456"}',
            "Mã xác thực của bạn: 123456",
            "Verification code\n123456",
            "123456\nOTP",
        ):
            with self.subTest(body=body):
                self.assertEqual(extract_otp(body), "123456")
        for body in (
            "Checking your browser 123456", "Phone: 12025550123",
            "no|Your verification code is 123456",
            '{"success":false,"otp":"123456"}',
            '{"status":"pending","otp":"123456"}',
            "Verification code: １２３４５６",
        ):
            with self.subTest(body=body):
                self.assertIsNone(extract_otp(body))
        for body in ("OTP: 123456; OTP: 654321",
                     'Reference 654321\nYour login code is 123456'):
            with self.subTest(body=body), self.assertRaises(ToolError):
                extract_otp(body)

    def test_primary_browser_waits_for_changed_code_in_new_format(self):
        url = "https://sms.example?token=synthetic"
        browser = MagicMock()
        page = browser.new_page.return_value
        page.url = "https://sms.example/?token=synthetic"
        page.goto.return_value.ok = True
        page.goto.return_value.headers = {}
        page.locator.return_value.inner_text.side_effect = [
            '{"otp":"111111"}', '{"otp":"123456"}']
        with patch("playwright.sync_api.sync_playwright") as start:
            start.return_value.__enter__.return_value.chromium.launch.return_value = browser
            self.assertEqual(wait_for_new_otp(url, "111111", interval=0.001), "123456")
        self.assertEqual(page.goto.call_count, 2)
        browser.close.assert_called_once()

    def test_browser_reads_root_url_after_browser_adds_slash(self):
        url = "https://sms.example?token=synthetic"
        browser = MagicMock()
        page = browser.new_page.return_value
        page.url = "https://sms.example/?token=synthetic"
        page.goto.return_value.ok = True
        page.goto.return_value.headers = {}
        page.locator.return_value.inner_text.return_value = "yes|123456"
        with patch("playwright.sync_api.sync_playwright") as start:
            start.return_value.__enter__.return_value.chromium.launch.return_value = browser
            self.assertEqual(wait_for_new_otp(url, None), "123456")

    def test_read_otp_fetches_plain_text_response(self):
        url = "https://apifc.net/smsrecord?token=secret"
        with patch("amazon_android.otp._OPENER.open", return_value=BytesIO(
            b"yes|Amazon: 123456 is your sign-in code."
        )):
            self.assertEqual(read_otp(url), "123456")

    def test_browser_fallback_reads_plain_amazon_sms_without_reload(self):
        url = "https://sms.example?token=synthetic"
        chrome, edge, visible = MagicMock(), MagicMock(), MagicMock()
        for browser in (chrome, edge):
            page = browser.new_page.return_value
            page.url = "https://sms.example/?token=synthetic"
            page.goto.return_value.ok = False
            page.goto.return_value.headers = {}
        page = visible.new_page.return_value
        page.url = "https://sms.example/?token=synthetic"
        page.goto.return_value.ok = True
        page.goto.return_value.headers = {}
        page.locator.return_value.inner_text.return_value = (
            "Amazon: 123456 is your sign-in code. For your security, don't share it. "
            "Amazon will never contact you to ask for this code.")
        with patch("playwright.sync_api.sync_playwright") as start:
            start.return_value.__enter__.return_value.chromium.launch.side_effect = [
                chrome, edge, visible]
            self.assertEqual(wait_for_new_otp(url, None, interval=0.001), "123456")
        page.goto.assert_called_once()
        visible.close.assert_called_once()

    def test_read_otp_error_does_not_include_token(self):
        url = "https://apifc.net/smsrecord?token=secret"
        with patch("amazon_android.otp._OPENER.open", side_effect=TimeoutError):
            with self.assertRaises(ToolError) as caught:
                read_otp(url)
        self.assertNotIn("secret", str(caught.exception))

    def test_uses_browser_without_direct_http_request(self):
        url = "https://apifc.net/smsrecord?token=test"
        with patch("amazon_android.otp.read_otp") as direct, \
             patch("amazon_android.otp._read_otp_in_browser", return_value="123456") as browser:
            self.assertEqual(wait_for_new_otp(url, None), "123456")
        direct.assert_not_called()
        self.assertEqual(browser.call_args.args, (url, None))

    def test_tries_edge_after_chrome_receives_a_blocked_page(self):
        url = "https://apifc.net/smsrecord?token=test"
        chrome, edge = MagicMock(), MagicMock()
        chrome.new_page.return_value.url = url
        chrome.new_page.return_value.goto.return_value.ok = False
        page = edge.new_page.return_value
        page.url = url
        page.goto.return_value.ok = True
        page.goto.return_value.headers = {}
        page.locator.return_value.inner_text.side_effect = [
            "no|Waiting", "yes|Amazon: 123456 is your sign-in code."]
        with patch("playwright.sync_api.sync_playwright") as start:
            launch = start.return_value.__enter__.return_value.chromium.launch
            launch.side_effect = [chrome, edge]
            self.assertEqual(wait_for_new_otp(url, None, interval=0.001), "123456")
        self.assertEqual([call.kwargs["channel"] for call in launch.call_args_list],
                         ["chrome", "msedge"])
        self.assertEqual(page.goto.call_count, 2)
        chrome.close.assert_called_once()
        edge.close.assert_called_once()

    def test_opens_visible_chrome_after_hidden_browsers_fail_and_closes_it(self):
        url = "https://apifc.net/smsrecord?token=test"
        chrome, edge, visible = MagicMock(), MagicMock(), MagicMock()
        for browser in (chrome, edge, visible):
            page = browser.new_page.return_value
            page.url = url
            response = page.goto.return_value
            response.ok = False
            response.headers = {"cf-mitigated": "challenge"}
        page = visible.new_page.return_value
        page.locator.return_value.inner_text.side_effect = [
            "Checking your browser", "yes|Amazon: 123456 is your sign-in code."]
        with patch("playwright.sync_api.sync_playwright") as start:
            launch = start.return_value.__enter__.return_value.chromium.launch
            launch.side_effect = [chrome, edge, visible]
            self.assertEqual(wait_for_new_otp(url, None, interval=0.001), "123456")
        self.assertEqual([(call.kwargs["channel"], call.kwargs["headless"])
                          for call in launch.call_args_list],
                         [("chrome", True), ("msedge", True), ("chrome", False)])
        page.goto.assert_called_once()  # Do not reload while a challenge is visible.
        for browser in (chrome, edge, visible):
            browser.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
