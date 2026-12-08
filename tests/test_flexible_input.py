import unittest
from unittest.mock import Mock

from amazon_android.bulk_input import (
    extract_valid_proxies, parse_bulk_payload, parse_records,
)
from amazon_android.batch_state import BatchDraft
from amazon_android.core import ToolError
from amazon_android.desktop import Window
from amazon_android.otp import otp_token
from amazon_android.proxy_reserve import ProxyReserve


class FlexibleInputTests(unittest.TestCase):
    def test_markdown_row_accepts_changing_provider_links(self):
        for url in ("https://sms.example?token=synthetic",
                    "https://other.example/path?key=synthetic",
                    "http://third.example/inbox"):
            with self.subTest(url=url):
                pasted = (f"| 12025550123 | Example1! | First Person | | | | | [{url}]({url}) |\n"
                          "| --- | --- | --- | --- | --- | --- | --- | --- |")
                for records in (parse_records(pasted, account_table=True),
                                parse_bulk_payload(pasted)[1]):
                    self.assertEqual([(row.phone, row.password, row.full_name, row.otp_url)
                                      for row in records],
                                     [("12025550123", "Example1!", "First Person", url)])

    def test_spare_paste_keeps_valid_proxy_among_notes(self):
        class Value:
            def get(self):
                return ""

        window = Window.__new__(Window)
        window.draft = BatchDraft()
        window.proxy_reserve = ProxyReserve(window.draft.batch_id)
        window.values = [{key: Value() for key in
                          ("host", "port", "username", "proxy_password")}
                         for _ in range(12)]
        window.bulk_feedback = {"spare": Mock()}
        window.bulk_boxes = {"spare": Mock()}
        window.run_note = Mock()

        window._apply_bulk_text("spare", "note\nproxy.example:1001:user:pass\nwrong:port:user:pass")

        self.assertEqual([item.host for item in window.proxy_reserve.snapshot()],
                         ["proxy.example"])
        window.bulk_boxes["spare"].delete.assert_called_once_with(0, "end")

    def test_same_token_from_two_hosts_keeps_both_account_rows(self):
        first = "https://apifc.net/smsrecord?token=synthetic-shared"
        second = "https://another-provider.com/smsrecord?token=synthetic-shared"
        pasted = (f"12025550123\tPassword1!\tFirst\t{first}\n"
                  f"12025550124\tPassword2!\tSecond\t{second}")

        self.assertNotEqual(otp_token(first), otp_token(second))
        self.assertEqual(otp_token(first), otp_token(first.replace("apifc.net", "APIFC.NET")))
        for records in (parse_records(pasted, account_table=True),
                        parse_bulk_payload(pasted)[1]):
            self.assertEqual([(row.phone, row.otp_url) for row in records],
                             [("12025550123", first), ("12025550124", second)])

    def test_extract_valid_proxies_skips_blank_and_unrelated_lines(self):
        pasted = (
            "\n  \t\nnot a proxy\n"
            "one.example:1001:user:pass1\n"
            "invalid.example:port:user:pass\n"
            "note two.example:1002:user:pass2\n"
            "three.example:1003:user:pass3 four.example:1004:user:pass4\n"
            "12025550123\tPassword1!\tFirst\t"
            "https://another-provider.com/smsrecord?token=synthetic\n"
        )

        proxies = extract_valid_proxies(pasted)
        self.assertEqual([(proxy.host, proxy.port) for proxy in proxies], [
            ("one.example", 1001), ("two.example", 1002),
            ("three.example", 1003), ("four.example", 1004),
        ])
        self.assertEqual(extract_valid_proxies(" \nnot a proxy\n"), [])

    def test_extract_valid_proxies_keeps_existing_limit(self):
        pasted = "\n".join(f"proxy{i}.example:1001:user:pass" for i in range(101))
        with self.assertRaisesRegex(ToolError, "100 proxy"):
            extract_valid_proxies(pasted)


if __name__ == "__main__":
    unittest.main()
