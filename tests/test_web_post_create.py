"""B9a Browser behavior using rendered pages and recorded ADB actions."""
import threading
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from amazon_android import web_reg_flow as flow
from amazon_android.cloud import CloudPhone
from amazon_android.post_menu import AttemptDeadline, RegistrationState
from amazon_android.runner import RunJob


class PostCreateBrowser:
    def __init__(self):
        self.now = 1000.0
        self.pages = {}
        self.scrolls = {}
        self.keys = {}
        self.actions = []
        self.stop = threading.Event()
        self.interrupt = None

    def node(self, label, y):
        return {"text": label, "bounds": f"[20,{y}][360,{y+32}]",
                "visible-to-user": "true", "vision": "true",
                "_screen_width": 400, "_screen_height": 900}

    def screen(self, phone, *_):
        slot = phone.serial
        page = self.pages.get(slot, "home")
        if page == "otp":
            return [self.node("Verify mobile number", 100),
                    self.node("Enter security code", 160)]
        if page == "foreign":
            return [self.node("https://example.org/", 30),
                    self.node("Search Amazon", 150), self.node("$49.00", 450)]
        if page == "dialog":
            return [self.node("System dialog", 200)]
        if page == "product":
            key = self.keys[slot]
            return [self.node(f"https://www.amazon.com/dp/{key}", 30),
                    self.node("Search Amazon", 150), self.node("About this item", 340),
                    self.node("Product details", 500)]
        return [self.node("https://www.amazon.com/", 30),
                self.node("Search Amazon", 150),
                self.node("$49.00", 450)]

    def adb(self, phone, *args, **_):
        slot = phone.serial
        self.actions.append((slot, args))
        if "swipe" in args:
            self.now += int(args[-1]) / 1000
            if self.pages.get(slot) != "product":
                self.scrolls[slot] = self.scrolls.get(slot, 0) + 1
                self.pages[slot] = "catalog"
        elif "tap" in args:
            self.pages[slot] = "product"
            index = int(slot.rsplit(":", 1)[-1]) - 5001
            self.keys[slot] = f"B{index+1:09d}"
        elif args[-1] == "KEYCODE_BACK":
            self.pages[slot] = "catalog"
        return SimpleNamespace(returncode=0, stdout="")

    def wait(self, seconds):
        self.now += seconds
        if self.interrupt and self.interrupt():
            self.stop.set()
        return self.stop.is_set()


class WebPostCreateTests(unittest.TestCase):
    def setUp(self):
        self.ui = PostCreateBrowser()
        for name, value in (("_visual", self.ui.screen),
                            ("cloud_adb", self.ui.adb),
                            ("time.monotonic", lambda: self.ui.now)):
            p = patch("amazon_android.web_reg_flow." + name, value)
            p.start()
            self.addCleanup(p.stop)
        p = patch.object(self.ui.stop, "wait", self.ui.wait)
        p.start()
        self.addCleanup(p.stop)

    def run_b9a(self, index, state=None, batch="distinct-product-test"):
        phone = CloudPhone(f"127.0.0.1:{5001+index}")
        state = state or RegistrationState(flow_mode="reg_by_web", web_create_sent=True)
        step = next(s for s in flow.build_web_reg_steps(phone, state)
                    if s.name.startswith("b9a "))
        step.action(RunJob(index, batch, None), AttemptDeadline(90), self.ui.stop)
        return state, phone

    def test_twelve_phones_finish_on_twelve_different_products(self):
        chosen = []
        for index in range(12):
            state, phone = self.run_b9a(index)
            self.assertTrue(state.web_post_done)
            self.assertEqual(self.ui.pages[phone.serial], "product")
            chosen.append(state.web_post_product_key)
        self.assertEqual(len(set(chosen)), 12)
        self.assertEqual(sum("KEYCODE_BACK" in a for _, a in self.ui.actions), 0)
        self.assertEqual(sum("tap" in a for _, a in self.ui.actions), 12)
        self.assertGreater(self.ui.scrolls["127.0.0.1:5012"],
                           self.ui.scrolls["127.0.0.1:5001"])

    def test_form_or_foreign_page_never_receives_a_swipe_or_tap(self):
        for page in ("otp", "foreign", "dialog"):
            with self.subTest(page=page):
                self.ui.pages["127.0.0.1:5001"] = page
                self.ui.actions.clear()
                with self.assertRaises(flow.WebStepBlocked):
                    self.run_b9a(0, batch="invalid-" + page)
                self.assertEqual(self.ui.actions, [])

    def test_system_dialog_over_amazon_home_blocks_browse(self):
        home = self.ui.screen(CloudPhone("127.0.0.1:5001"))
        covered = home + [self.ui.node("System dialog", 300)]
        with patch("amazon_android.web_reg_flow._visual", return_value=covered):
            with self.assertRaises(flow.WebStepBlocked):
                self.run_b9a(0, batch="covered-home")
        self.assertEqual(self.ui.actions, [])

    def test_create_marker_is_required_and_resume_points_to_b9a(self):
        state = RegistrationState(flow_mode="reg_by_web")
        with self.assertRaises(flow.WebStepBlocked):
            self.run_b9a(0, state, batch="no-create")
        self.assertEqual(self.ui.actions, [])
        state.web_create_sent = True
        phone = CloudPhone("127.0.0.1:5001")
        self.assertEqual(flow.resume_web_index(phone, self.ui.stop, state), 11)

    def test_duplicate_asin_returns_once_then_finds_another(self):
        original = self.ui.adb

        def duplicate_first(phone, *args, **kwargs):
            result = original(phone, *args, **kwargs)
            if "tap" in args and phone.serial.endswith("5002") and \
                    sum("tap" in action for slot, action in self.ui.actions
                        if slot == phone.serial) == 1:
                self.ui.keys[phone.serial] = "B000000001"
            return result

        with patch("amazon_android.web_reg_flow.cloud_adb", side_effect=duplicate_first):
            first, _ = self.run_b9a(0, batch="duplicate-asins")
            second, phone = self.run_b9a(1, batch="duplicate-asins")
        self.assertNotEqual(first.web_post_product_key, second.web_post_product_key)
        self.assertEqual(sum(action[-1] == "KEYCODE_BACK" for slot, action in self.ui.actions
                             if slot == phone.serial), 1)

    def test_stop_after_tap_resumes_without_second_tap(self):
        state = RegistrationState(flow_mode="reg_by_web", web_create_sent=True)
        self.ui.interrupt = lambda: bool(self.ui.keys)
        with self.assertRaises(flow.WebStepBlocked):
            self.run_b9a(2, state, batch="stop-after-tap")
        self.ui.interrupt = None
        self.ui.stop.clear()
        self.run_b9a(2, state, batch="stop-after-tap")
        self.assertEqual(sum("tap" in action for slot, action in self.ui.actions
                             if slot.endswith("5003")), 1)

    def test_stop_after_last_product_scroll_does_not_repeat_it(self):
        state = RegistrationState(flow_mode="reg_by_web", web_create_sent=True)
        self.ui.interrupt = lambda: state.web_post_view_until is not None
        with self.assertRaises(flow.WebStepBlocked):
            self.run_b9a(3, state, batch="stop-during-view")
        before = sum("swipe" in action for slot, action in self.ui.actions
                     if slot.endswith("5004"))
        self.ui.interrupt = None
        self.ui.stop.clear()
        self.run_b9a(3, state, batch="stop-during-view")
        after = sum("swipe" in action for slot, action in self.ui.actions
                    if slot.endswith("5004"))
        self.assertEqual(after, before)
        self.assertTrue(state.web_post_done)

    def test_missing_asin_pauses_on_product_without_claiming_uniqueness(self):
        original = self.ui.screen
        state = RegistrationState(flow_mode="reg_by_web", web_create_sent=True)

        def no_asin(phone, *_):
            nodes = original(phone)
            if self.ui.pages.get(phone.serial) == "product":
                nodes[0]["text"] = "https://www.amazon.com/gp/unknown/item"
                nodes.append(self.ui.node("Brand: Example", 280))
                nodes.append(self.ui.node("4.5 out of 5 stars", 310))
            return nodes

        with patch("amazon_android.web_reg_flow._visual", side_effect=no_asin):
            with self.assertRaises(flow.WebStepBlocked):
                self.run_b9a(4, state, batch="missing-asin")
        self.assertEqual(sum("tap" in action for _, action in self.ui.actions), 1)
        self.assertFalse(state.web_post_done)
        self.assertEqual(state.web_post_product_key, "")

    def test_concurrent_reservation_cannot_assign_same_asin_twice(self):
        barrier = threading.Barrier(2)
        outcomes = []

        def claim(index):
            state = RegistrationState()
            barrier.wait()
            outcomes.append(flow._reserve_post_product(
                RunJob(index, "simultaneous-asins", None), state, "B000000999"))

        threads = [threading.Thread(target=claim, args=(i,)) for i in (0, 1)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=2)
        self.assertEqual(sorted(outcomes), [False, True])

    def test_mobile_product_url_with_specifications_yields_asin(self):
        nodes = [self.ui.node("https://www.amazon.com/gp/aw/d/B000000777", 30),
                 self.ui.node("Search Amazon", 150),
                 self.ui.node("Specifications", 340)]
        self.assertEqual(flow._post_product_key(nodes), "B000000777")

    def test_url_change_with_listing_price_is_not_a_loaded_detail(self):
        nodes = [self.ui.node("https://www.amazon.com/dp/B000000888", 30),
                 self.ui.node("Search Amazon", 150), self.ui.node("$48.00", 450)]
        self.assertEqual(flow._post_product_key(nodes), "")

    def test_page_change_during_final_view_wait_does_not_finish_b9a(self):
        state = RegistrationState(flow_mode="reg_by_web", web_create_sent=True)
        original_wait = self.ui.wait

        def redirect_on_view(seconds):
            stopped = original_wait(seconds)
            if state.web_post_view_until is not None:
                self.ui.pages["127.0.0.1:5001"] = "foreign"
            return stopped

        with patch.object(self.ui.stop, "wait", side_effect=redirect_on_view):
            with self.assertRaises(flow.WebStepBlocked):
                self.run_b9a(0, state, batch="redirect-during-view")
        self.assertFalse(state.web_post_done)

    def test_stop_before_home_drag_does_not_count_unsent_drag(self):
        state = RegistrationState(flow_mode="reg_by_web", web_create_sent=True)
        original_wait = flow._wait_visual

        def stop_after_read(*args, **kwargs):
            nodes = original_wait(*args, **kwargs)
            self.ui.stop.set()
            return nodes

        with patch("amazon_android.web_reg_flow._wait_visual", side_effect=stop_after_read):
            with self.assertRaises(flow.WebStepBlocked):
                self.run_b9a(0, state, batch="stop-before-drag")
        self.assertEqual(state.web_post_scrolls, 0)
        self.assertEqual(self.ui.actions, [])

    def test_stop_after_duplicate_back_never_sends_second_back(self):
        first, _ = self.run_b9a(0, batch="duplicate-back-stop")
        self.assertEqual(first.web_post_product_key, "B000000001")
        state = RegistrationState(flow_mode="reg_by_web", web_create_sent=True)
        original = self.ui.adb

        def duplicate_then_stop(phone, *args, **kwargs):
            result = original(phone, *args, **kwargs)
            if "tap" in args and phone.serial.endswith("5002") and \
                    sum("tap" in a for slot, a in self.ui.actions
                        if slot == phone.serial) == 1:
                self.ui.keys[phone.serial] = "B000000001"
            if args[-1] == "KEYCODE_BACK":
                self.ui.pages[phone.serial] = "dialog"  # Result is not yet observable.
            return result

        with patch("amazon_android.web_reg_flow.cloud_adb", side_effect=duplicate_then_stop):
            with self.assertRaises(flow.WebStepBlocked):
                self.run_b9a(1, state, batch="duplicate-back-stop")
        self.assertTrue(state.web_post_back_sent)
        self.ui.pages["127.0.0.1:5002"] = "catalog"
        self.run_b9a(1, state, batch="duplicate-back-stop")
        self.assertEqual(sum(a[-1] == "KEYCODE_BACK" for slot, a in self.ui.actions
                             if slot.endswith("5002")), 1)


if __name__ == "__main__":
    unittest.main()
