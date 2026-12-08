import unittest
import subprocess
from unittest.mock import patch

from amazon_android.cloud import CloudPhone
from amazon_android.core import AMAZON_PACKAGE, ToolError
from amazon_android.home_menu import _nodes, open_home_menu


class HomeMenuTests(unittest.TestCase):
    def test_morelogin_notification_prompt_allows_amazon_only(self):
        phone = CloudPhone('127.0.0.1:12345')
        system = 'com.google.android.permissioncontroller'
        prompt = [{'package': system, 'text': 'Allow Amazon Shopping to send you notifications?'},
                  {'package': system, 'text': 'ALLOW', 'resource-id': system + ':id/permission_allow_button', 'bounds': '[10,10][100,60]'}]
        menu = [{'text': 'Shop by category', 'package': AMAZON_PACKAGE}]
        with patch('amazon_android.home_menu._nodes', side_effect=[prompt, menu]), \
             patch('amazon_android.home_menu._tap') as tap, \
             patch('amazon_android.home_menu.time.sleep'):
            self.assertEqual(open_home_menu(phone, allow_notification_prompt=True)['stage'], 'HOME_MENU_OPEN')
        tap.assert_called_once_with(phone, prompt[1])

    def test_notification_prompt_for_other_app_is_not_accepted(self):
        from amazon_android.home_menu import _notification_allow_button
        system = 'com.google.android.permissioncontroller'
        nodes = [{'package': system, 'text': 'Allow Other App to send you notifications?'},
                 {'package': system, 'text': 'ALLOW'}]
        self.assertIsNone(_notification_allow_button(nodes))

    def test_nodes_can_read_system_only_amazon_notification_dialog(self):
        phone = CloudPhone('127.0.0.1:12345')
        system = 'com.google.android.permissioncontroller'
        xml = (f'<hierarchy><node package="{system}" text="Allow Amazon Shopping to send you notifications?" />'
               f'<node package="{system}" text="ALLOW" resource-id="{system}:id/permission_allow_button" bounds="[10,10][100,60]" />'
               '</hierarchy>')
        outputs = [subprocess.CompletedProcess([], 0, 'dumped to: /sdcard/amazon_tool_menu.xml', ''),
                   subprocess.CompletedProcess([], 0, xml, '')]
        with patch('amazon_android.home_menu.cloud_adb', side_effect=outputs):
            nodes = _nodes(phone, allow_notification_prompt=True)
        self.assertEqual(nodes[1]['text'], 'ALLOW')

    def test_notification_button_prefers_system_id_over_duplicate_text_child(self):
        from amazon_android.home_menu import _notification_allow_button
        system = 'com.google.android.permissioncontroller'
        button = {'package': system, 'text': 'ALLOW', 'bounds': '[10,10][100,60]',
                  'resource-id': system + ':id/permission_allow_button'}
        nodes = [{'package': system, 'text': 'Allow Amazon Shopping to send you notifications?'},
                 button, {'package': system, 'text': 'ALLOW', 'bounds': '[30,20][80,50]'}]
        self.assertIs(_notification_allow_button(nodes), button)

    def test_first_launch_uses_android_back_instead_of_skip(self):
        phone = CloudPhone("127.0.0.1:12345")
        skip = [{"text": "Skip sign in", "class": "android.widget.Button",
                 "bounds": "[20,100][200,140]"}]
        menu = [{"text": "Shop by category", "package": AMAZON_PACKAGE}]
        with patch("amazon_android.home_menu._nodes", side_effect=[skip, menu]), \
             patch("amazon_android.home_menu.cloud_adb") as adb, \
             patch("amazon_android.home_menu._tap") as tap, \
             patch("amazon_android.home_menu.time.sleep"):
            self.assertEqual(open_home_menu(phone)["stage"], "HOME_MENU_OPEN")
        adb.assert_called_once_with(phone, "shell", "input", "keyevent", "4")
        tap.assert_not_called()

    def test_leaves_account_verification_screen_untouched(self):
        phone = CloudPhone("127.0.0.1:12345")
        with patch("amazon_android.home_menu._nodes", return_value=[
            {"text": "Authentication required", "package": AMAZON_PACKAGE},
            {"text": "Verify mobile number", "package": AMAZON_PACKAGE},
        ]), patch("amazon_android.home_menu._tap") as tap:
            with self.assertRaisesRegex(ToolError, "xác minh tài khoản"):
                open_home_menu(phone, timeout=1)
        tap.assert_not_called()

    def test_accepts_valid_android_dump_after_interrupted_adb_exit(self):
        phone = CloudPhone("127.0.0.1:12345")
        path = "/sdcard/amazon_tool_menu.xml"
        dumped = subprocess.CompletedProcess([], 3221225786,
                                             f"UI hierchary dumped to: {path}\n", "")
        xml = f'<hierarchy><node package="{AMAZON_PACKAGE}" text="Skip sign in" /></hierarchy>'
        read = subprocess.CompletedProcess([], 0, xml, "")
        with patch("amazon_android.home_menu.cloud_adb", side_effect=[dumped, read]) as adb:
            nodes = _nodes(phone)
        self.assertEqual(nodes[0]["text"], "Skip sign in")
        self.assertEqual(adb.call_count, 2)

    def test_retries_failed_dump_before_reading_xml(self):
        phone = CloudPhone("127.0.0.1:12345")
        path = "/sdcard/amazon_tool_menu.xml"
        failed = subprocess.CompletedProcess([], 3221225786, "", "")
        dumped = subprocess.CompletedProcess([], 0, f"dumped to: {path}", "")
        xml = f'<hierarchy><node package="{AMAZON_PACKAGE}" /></hierarchy>'
        read = subprocess.CompletedProcess([], 0, xml, "")
        with patch("amazon_android.home_menu.cloud_adb",
                   side_effect=[failed, dumped, read]) as adb, \
             patch("amazon_android.home_menu.time.sleep"):
            nodes = _nodes(phone)
        self.assertEqual(nodes[0]["package"], AMAZON_PACKAGE)
        self.assertEqual(adb.call_count, 3)

    def test_category_heading_with_or_without_period_confirms_menu(self):
        phone = CloudPhone("127.0.0.1:12345")
        for heading in ("Shop by category", "Shop by category.",
                        "Shop by Category"):
            with self.subTest(heading=heading), patch(
                "amazon_android.home_menu._nodes",
                return_value=[{"text": heading, "package": "com.amazon.mShop.android.shopping"}],
            ):
                self.assertEqual(open_home_menu(phone, timeout=1)["stage"], "HOME_MENU_OPEN")


if __name__ == "__main__":
    unittest.main()
