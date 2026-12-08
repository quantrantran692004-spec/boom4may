"""Browser address steps use the circled text, with no whole-page template."""
import threading
import unittest
from types import SimpleNamespace
from unittest.mock import patch
from PIL import Image, ImageDraw

from amazon_android import web_reg_flow as flow
from amazon_android.cloud import CloudPhone
from amazon_android.post_menu import AttemptDeadline, RegistrationState
from amazon_android.runner import RunJob


class AddressBrowser:
    def __init__(self):
        self.now = 1000.0
        self.page = "product"
        self.typed = ""
        self.focused = False
        self.checked = False
        self.actions = []
        self.stop = threading.Event()
        self.interrupt = None

    def node(self, label, x, y):
        return {"text": label, "bounds": f"[{x},{y}][{x+230},{y+32}]",
                "visible-to-user": "true", "vision": "true",
                "_screen_width": 440, "_screen_height": 900}

    def screen(self, *_):
        url = "https://www.amazon.com/dp/B000000001" if self.page == "product" \
              else "https://www.amazon.com/"
        nodes = [self.node(url, 10, 30)]
        if self.page == "product":
            nodes += [self.node("About this item", 20, 330)]
        elif self.page == "home":
            nodes += [self.node("Deliver to 70119 - Update", 30, 250)]
        elif self.page == "location":
            nodes += [self.node("Manage address", 30, 315),
                      self.node("Books", 70, 340)]
        elif self.page == "addresses":
            nodes += [self.node("Add a new address", 35, 315)]
        elif self.page == "choose":
            nodes += [self.node("Enter an address manually", 15, 380)]
        elif self.page == "street":
            nodes += [self.node("Street address", 15, 290),
                      self.node("Street address or P.O. Box", 28, 330)]
            if self.typed:
                nodes += [self.node(self.typed, 30, 330),
                          self.node(self.typed + "1 Main St", 32, 390)]
        elif self.page == "form":
            nodes += [self.node("Make this my default address", 59, 410),
                      self.node("Add address", 145, 592)]
        return nodes

    def adb(self, phone, *args, **kwargs):
        self.actions.append(args)
        if "input_text" in kwargs:
            self.typed += kwargs["input_text"].strip().split()[-1]
            return SimpleNamespace(returncode=0, stdout="")
        if args[-1] == "KEYCODE_BACK":
            self.page = "home"
        elif "tap" in args:
            x, y = map(int, args[-2:])
            if self.page == "home": self.page = "location"
            elif self.page == "location": self.page = "addresses"
            elif self.page == "addresses": self.page = "choose"
            elif self.page == "choose": self.page = "street"
            elif self.page == "street":
                if y > 360: self.page = "form"
                else: self.focused = True
            elif self.page == "form":
                if y < 520: self.checked = not self.checked
                else: self.page = "done"
        elif "swipe" in args:
            self.now += int(args[-1]) / 1000
        return SimpleNamespace(returncode=0, stdout="")

    def wait(self, seconds):
        self.now += seconds
        if self.interrupt and self.interrupt():
            self.stop.set()
        return self.stop.is_set()


class WebAddressTests(unittest.TestCase):
    def setUp(self):
        self.ui = AddressBrowser()
        self.phone = CloudPhone("127.0.0.1:5001")
        self.state = RegistrationState(flow_mode="reg_by_web", web_create_sent=True,
                                       web_post_done=True, web_post_product_key="B000000001",
                                       create_address_proxy_prefix="465")
        self.job = RunJob(0, "web-address-synthetic", None)
        self.steps = flow.build_web_reg_steps(self.phone, self.state)
        for name, value in (("_visual", self.ui.screen),
                            ("cloud_adb", self.ui.adb),
                            ("time.monotonic", lambda: self.ui.now)):
            p = patch("amazon_android.web_reg_flow." + name, value)
            p.start()
            self.addCleanup(p.stop)
        p = patch("amazon_android.post_menu.cloud_adb", self.ui.adb)
        p.start()
        self.addCleanup(p.stop)
        p = patch.object(self.ui.stop, "wait", self.ui.wait)
        p.start()
        self.addCleanup(p.stop)

    def run_step(self, number):
        step = next(s for s in self.steps if s.name.startswith(f"b{number} "))
        step.action(self.job, AttemptDeadline(90), self.ui.stop)

    def test_b10_to_b17_follow_text_and_finish_after_add_tap(self):
        self.assertEqual([s.name.split()[0] for s in self.steps[-8:]],
                         ["b10", "b11", "b12", "b13", "b14", "b15", "b16", "b17"])
        for number in range(10, 18):
            self.run_step(number)
        self.assertEqual(self.ui.page, "done")
        self.assertEqual(self.ui.typed, "465")
        self.assertTrue(self.ui.checked)
        self.assertEqual(sum(a[-1] == "KEYCODE_BACK" for a in self.ui.actions), 1)
        self.assertEqual(self.state.web_address_completed, set(range(10, 18)))

    def test_manage_address_split_across_two_ocr_lines_is_clickable(self):
        self.ui.page = "location"
        self.state.web_address_completed.add(10)
        self.run_step(11)
        self.assertEqual(self.ui.page, "addresses")

    def test_street_placeholder_receives_focus_before_typing(self):
        self.ui.page = "street"
        self.state.web_address_completed.update(range(10, 14))
        self.run_step(14)
        self.assertTrue(self.ui.focused)
        self.assertEqual(self.ui.typed, "")

    def test_continue_after_prefix_sent_does_not_type_again(self):
        self.ui.page = "street"
        self.state.web_address_completed.update(range(10, 15))
        self.ui.interrupt = lambda: self.ui.typed == "465"
        with self.assertRaises(flow.WebStepBlocked):
            self.run_step(15)
        self.ui.stop.clear()
        self.ui.interrupt = None
        self.run_step(15)
        self.assertEqual(self.ui.typed, "465")
        self.assertEqual(self.ui.page, "form")

    def test_no_full_page_heading_is_required_for_add_address(self):
        self.ui.page = "form"
        self.state.web_address_completed.update(range(10, 17))
        self.run_step(17)
        self.assertEqual(self.ui.page, "done")

    def test_explicit_foreign_url_blocks_address_input(self):
        self.ui.page = "street"
        self.state.web_address_completed.update(range(10, 15))
        foreign = [self.ui.node("https://example.org/", 10, 30)] + self.ui.screen()[1:]
        with patch("amazon_android.web_reg_flow._visual", return_value=foreign):
            with self.assertRaises(flow.WebStepBlocked):
                self.run_step(15)
        self.assertEqual(self.ui.typed, "")

    def test_b10_uses_visible_delivery_label_without_back(self):
        self.ui.page = "home"
        self.run_step(10)
        self.assertEqual(self.ui.page, "location")
        self.assertFalse(any(a[-1] == "KEYCODE_BACK" for a in self.ui.actions))

    def test_b10_delivery_and_update_in_separate_ocr_nodes(self):
        self.ui.page = "home"
        original = self.ui.screen

        def split_banner(*args):
            nodes = original(*args)
            nodes = [n for n in nodes if n["text"] != "Deliver to 70119 - Update"]
            update = self.ui.node("Update", 210, 251)
            update["bounds"] = "[210,251][280,275]"
            nodes.extend([self.ui.node("Deliver to 70119", 30, 250), update])
            return nodes

        with patch("amazon_android.web_reg_flow._visual", side_effect=split_banner):
            self.run_step(10)
        self.assertEqual(self.ui.page, "location")
        tap = next(a for a in self.ui.actions if "tap" in a)
        self.assertGreaterEqual(int(tap[-2]), 210)

    def test_b10_uncertain_back_is_not_repeated_on_continue(self):
        original = self.ui.adb

        def timeout_after_back(phone, *args, **kwargs):
            result = original(phone, *args, **kwargs)
            if args[-1] == "KEYCODE_BACK":
                raise flow.WebStepBlocked("ADB timeout")
            return result

        with patch("amazon_android.web_reg_flow.cloud_adb", side_effect=timeout_after_back):
            with self.assertRaises(flow.WebStepBlocked):
                self.run_step(10)
        self.assertTrue(self.state.web_address_back_sent)
        self.run_step(10)
        self.assertEqual(self.ui.page, "location")
        self.assertEqual(sum(a[-1] == "KEYCODE_BACK" for a in self.ui.actions), 1)

    def test_b10_does_not_scroll_product_if_back_was_not_delivered(self):
        self.state.web_address_back_sent = True
        with self.assertRaises(flow.WebStepBlocked):
            self.run_step(10)
        self.assertFalse(any("swipe" in a for a in self.ui.actions))

    def test_b10_scrolls_for_delivery_when_url_bar_is_hidden(self):
        original = self.ui.screen
        listing_reads = 0

        def hidden_url(*args):
            nonlocal listing_reads
            nodes = original(*args)
            if self.ui.page != "home":
                return nodes
            listing_reads += 1
            if listing_reads <= 2:
                return [self.ui.node("Today's deals", 20, 350)]
            return [n for n in nodes if not n["text"].startswith("https://")]

        with patch("amazon_android.web_reg_flow._visual", side_effect=hidden_url):
            self.run_step(10)
        self.assertEqual(self.ui.page, "location")
        self.assertTrue(any("swipe" in a for a in self.ui.actions))

    def test_b10_backs_out_of_deep_product_without_detail_heading(self):
        original = self.ui.screen

        def deep_product(*args):
            nodes = original(*args)
            if self.ui.page == "product":
                return [n for n in nodes if n["text"] != "About this item"]
            return nodes

        with patch("amazon_android.web_reg_flow._visual", side_effect=deep_product):
            self.run_step(10)
        self.assertEqual(self.ui.page, "location")
        self.assertEqual(sum(a[-1] == "KEYCODE_BACK" for a in self.ui.actions), 1)

    def test_b10_backs_out_of_product_with_collapsed_url_bar(self):
        original = self.ui.screen

        def collapsed_product(*args):
            nodes = original(*args)
            if self.ui.page == "product":
                return [n for n in nodes if not n["text"].startswith("https://")]
            return nodes

        with patch("amazon_android.web_reg_flow._visual", side_effect=collapsed_product):
            self.run_step(10)
        self.assertEqual(self.ui.page, "location")
        self.assertEqual(sum(a[-1] == "KEYCODE_BACK" for a in self.ui.actions), 1)

    def test_b16_uncertain_tap_is_never_repeated(self):
        self.ui.page = "form"
        self.state.web_address_completed.update(range(10, 16))
        original = self.ui.adb

        def timeout_after_tap(phone, *args, **kwargs):
            result = original(phone, *args, **kwargs)
            if "tap" in args:
                raise flow.WebStepBlocked("ADB timeout")
            return result

        with patch("amazon_android.web_reg_flow.cloud_adb", side_effect=timeout_after_tap):
            with self.assertRaises(flow.WebStepBlocked):
                self.run_step(16)
        self.assertTrue(self.ui.checked)
        self.run_step(16)
        self.assertTrue(self.ui.checked)
        self.assertEqual(sum("tap" in a for a in self.ui.actions), 1)

    def test_resume_follows_address_progress_without_replaying_create(self):
        self.assertEqual(flow.resume_web_index(self.phone, self.ui.stop, self.state), 12)
        self.state.web_address_completed.update(range(10, 14))
        self.assertEqual(flow.resume_web_index(self.phone, self.ui.stop, self.state), 16)
        self.state.web_address_completed.update(range(14, 18))
        self.assertEqual(flow.resume_web_index(self.phone, self.ui.stop, self.state), 19)

    def test_resume_adopts_manually_opened_web_address_screens(self):
        for mode in ('reg_by_web', 'login_by_web'):
            for page, number in (('location', 11), ('addresses', 12),
                                 ('choose', 13), ('street', 14)):
                with self.subTest(mode=mode, page=page):
                    self.ui.page = page
                    state = RegistrationState(flow_mode=mode)
                    steps = flow.build_web_reg_steps(self.phone, state)
                    target = flow.resume_web_index(self.phone, self.ui.stop, state, current=6)
                    self.assertTrue(steps[target].name.startswith(f'b{number} '))
                    self.assertTrue(state.web_create_sent)
                    self.assertTrue(state.web_post_done)
                    self.assertEqual(state.web_address_completed, set(range(10, number)))

    def test_resume_adopts_manually_selected_web_address(self):
        self.ui.page = 'form'
        nodes = self.ui.screen() + [self.ui.node('98103', 30, 350)]
        with patch('amazon_android.web_reg_flow._visual', return_value=nodes):
            target = flow.resume_web_index(self.phone, self.ui.stop, self.state, current=12)
        self.assertTrue(self.steps[target].name.startswith('b16 '))
        self.assertEqual(self.state.web_address_completed, set(range(10, 16)))

    def test_resume_recognizes_manually_saved_web_address(self):
        nodes = [self.ui.node('https://www.amazon.com/', 10, 30),
                 self.ui.node('Address saved', 20, 200)]
        with patch('amazon_android.web_reg_flow._visual', return_value=nodes):
            target = flow.resume_web_index(self.phone, self.ui.stop, self.state, current=16)
        self.assertTrue(self.steps[target].name.startswith('b17 '))
        self.assertEqual(self.state.web_address_completed, set(range(10, 18)))
        self.steps[target].action(self.job, AttemptDeadline(90), self.ui.stop)

    def test_resume_selected_address_scrolls_to_default_checkbox(self):
        upper = [self.ui.node('https://www.amazon.com/', 10, 30),
                 self.ui.node('Street address', 15, 150),
                 self.ui.node('ZIP Code', 15, 250), self.ui.node('98103', 15, 290),
                 self.ui.node('City', 230, 250)]
        lower = [self.ui.node('https://www.amazon.com/', 10, 30),
                 self.ui.node('Make this my default address', 60, 410)]
        with patch('amazon_android.web_reg_flow._visual', return_value=upper):
            target = flow.resume_web_index(self.phone, self.ui.stop, self.state, current=12)
        self.assertTrue(self.steps[target].name.startswith('b16 '))
        with patch('amazon_android.web_reg_flow._web_address_read', side_effect=[upper, lower]), \
             patch('amazon_android.web_reg_flow._web_default_checked', return_value=False), \
             patch('amazon_android.web_reg_flow._slow_drag') as drag, \
             patch('amazon_android.web_reg_flow._tap') as tap:
            self.steps[target].action(self.job, AttemptDeadline(90), self.ui.stop)
        drag.assert_called_once()
        tap.assert_called_once()
        self.assertIn(16, self.state.web_address_completed)

    def test_manual_prefix_already_showing_suggestions_is_not_retyped(self):
        self.ui.page, self.ui.typed = "street", "465"
        self.state.web_address_completed.update(range(10, 15))
        self.run_step(15)
        self.assertEqual(self.ui.typed, "465")
        self.assertEqual(self.ui.page, "form")

    def test_visible_prefix_with_delayed_suggestion_is_not_retyped(self):
        self.ui.page, self.ui.typed = "street", "465"
        self.state.web_address_completed.update(range(10, 15))
        original = self.ui.screen
        reads = 0

        def delayed(*args):
            nonlocal reads
            reads += 1
            nodes = original(*args)
            if reads == 1:
                return [n for n in nodes if n["text"] != "4651 Main St"]
            return nodes

        with patch("amazon_android.web_reg_flow._visual", side_effect=delayed):
            self.run_step(15)
        self.assertEqual(self.ui.typed, "465")
        self.assertEqual(self.ui.page, "form")

    def test_b16_skips_box_already_checked_on_live_image(self):
        self.ui.page = "form"
        self.state.web_address_completed.update(range(10, 16))
        image = Image.new("RGB", (440, 900), "white")
        ImageDraw.Draw(image).rectangle((20, 410, 43, 434), fill=(36, 112, 174))
        nodes = self.ui.screen()
        for node in nodes:
            node["_image"] = image
        with patch("amazon_android.web_reg_flow._visual", return_value=nodes):
            self.run_step(16)
        self.assertFalse(any("tap" in a for a in self.ui.actions))
        self.assertIn(16, self.state.web_address_completed)


if __name__ == "__main__":
    unittest.main()
