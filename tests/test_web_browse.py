"""Browser boundary fixtures; all phone actions are recorded, never delivered."""
import threading
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from amazon_android import web_reg_flow as flow
from amazon_android.cloud import CloudPhone
from amazon_android.post_menu import AttemptDeadline, RegistrationState
from amazon_android.runner import RunJob


class BrowserFixture:
    def __init__(self, width=400, height=900):
        self.width, self.height = width, height
        self.now = 1000.0
        self.page = "home"
        self.actions = []
        self.stop = threading.Event()
        self.interrupt = None
        self.no_products = False
        self.lose_return_page = False

    def node(self, text, x, y, w=100, h=25):
        return {"text": text, "bounds": f"[{x},{y}][{x+w},{y+h}]",
                "visible-to-user": "true", "vision": "true",
                "_screen_width": self.width, "_screen_height": self.height}

    def screen(self, *_):
        if self.page == "unknown":
            return [self.node("Loading", 10, 200)]
        if self.page == "google":
            self.page = "home"
            return [self.node("https://www.google.com/", 10, 30),
                    self.node("Google", 10, 150), self.node("Sign in", 10, 180)]
        url = "https://www.amazon.com/dp/ANYTHING" if self.page == "product" else "https://www.amazon.com/"
        nodes = [self.node(url, 10, 30, 250)]
        if self.page in {"home", "product"}:
            nodes += [self.node("Search Amazon", 10, 150),
                      self.node("Sign in", 220, 110)]
        if self.page == "product":
            nodes += [self.node("About this item", 10, 300),
                      self.node("Add to Cart", 10, 500)]
        elif self.page == "catalog" and not self.no_products:
            # Different names/positions/sizes are deliberately independent of
            # the illustrative screenshots and seasonal promotional labels.
            nodes += [self.node("Unrelated goods", 12, self.height//3),
                      self.node("$37.49", 20, self.height//2),
                      self.node("$82.00", self.width//2, self.height*2//3),
                      self.node("Join Prime", 15, 100),
                      self.node("Open", 15, self.height-50)]
        return nodes

    def adb(self, phone, *args, **_):
        self.actions.append((self.now, args))
        if "swipe" in args:
            self.now += int(args[-1])/1000
            upward_content = int(args[-4]) > int(args[-2])
            if self.page != "product":
                self.page = "catalog" if upward_content else "home"
        elif "tap" in args:
            self.page = "product"
        elif args[-1] == "KEYCODE_BACK":
            self.page = "unknown" if self.lose_return_page else "catalog"
        return SimpleNamespace(returncode=0, stdout="")

    def wait(self, seconds):
        self.now += seconds
        if self.interrupt and self.interrupt():
            self.stop.set()
        return self.stop.is_set()


class WebBrowseTests(unittest.TestCase):
    def setUp(self):
        self.phone = CloudPhone("127.0.0.1:5001")
        self.state = RegistrationState(flow_mode="reg_by_web")
        self.job = RunJob(0, "synthetic", None)
        self.ui = BrowserFixture()
        self.steps = flow.build_web_reg_steps(self.phone, self.state)
        for name, replacement in (("_visual", self.ui.screen),
                                  ("_snapshot", self.ui.screen),
                                  ("cloud_adb", self.ui.adb),
                                  ("time.monotonic", lambda: self.ui.now)):
            p = patch("amazon_android.web_reg_flow." + name, replacement)
            p.start()
            self.addCleanup(p.stop)
        p = patch.object(self.ui.stop, "wait", self.ui.wait)
        p.start()
        self.addCleanup(p.stop)

    def run_step(self, name):
        steps = {s.name.split()[0]: s for s in self.steps}
        self.assertIn(name, steps, "Missing instructed browse step")
        steps[name].action(self.job, AttemptDeadline(90), self.ui.stop)

    def test_browse_runs_between_url_and_sign_in(self):
        self.assertEqual([s.name.split()[0] for s in self.steps],
                         ["b1", "b2", "b2a", "b2b", "b3", "b4", "b5", "b6", "b7", "b8", "b9", "b9a",
                          "b10", "b11", "b12", "b13", "b14", "b15", "b16", "b17"])

    def test_home_waits_for_rendered_content_then_uses_multiple_slow_drags(self):
        self.ui.page = "google"
        self.run_step("b2a")
        swipes = [args for _, args in self.ui.actions if "swipe" in args]
        self.assertGreaterEqual(len(swipes), 3)
        for args in swipes:
            self.assertGreater(int(args[-4]), int(args[-2]))
            self.assertGreaterEqual(int(args[-1]), 1600)
            self.assertLessEqual(int(args[-1]), 2100)
        self.assertTrue(self.state.web_browse_home_done)
        self.assertFalse(any("tap" in args for _, args in self.ui.actions))

    def test_product_view_loads_scrolls_waits_and_returns_before_sign_in(self):
        self.ui.page = "catalog"
        self.run_step("b2b")
        tap = next(t for t, a in self.ui.actions if "tap" in a)
        scrolls = [(t, a) for t, a in self.ui.actions if "swipe" in a]
        back = next(t for t, a in self.ui.actions if a[-1] == "KEYCODE_BACK")
        self.assertGreaterEqual(scrolls[0][0]-tap, 2)
        self.assertLessEqual(scrolls[0][0]-tap, 3)
        scroll_finished = scrolls[-1][0] + int(scrolls[-1][1][-1])/1000
        self.assertGreaterEqual(back-scroll_finished, 4)
        self.assertLessEqual(back-scroll_finished, 5)
        self.assertTrue(self.state.web_browse_done)
        self.assertEqual(self.ui.page, "catalog")
        self.run_step("b3")
        self.assertEqual(self.ui.actions[-1][1][2], "tap")

    def test_each_screen_size_selects_a_live_product_without_matching_its_name(self):
        for width, height in [(400, 900), (720, 1440)]:
            with self.subTest(size=(width, height)):
                self.ui.width, self.ui.height = width, height
                self.ui.page = "catalog"
                self.state = RegistrationState(flow_mode="reg_by_web")
                self.steps = flow.build_web_reg_steps(self.phone, self.state)
                self.ui.actions.clear()
                self.run_step("b2b")
                args = next(a for _, a in self.ui.actions if "tap" in a)
                x, y = map(int, args[-2:])
                self.assertTrue(0 < x < width)
                self.assertTrue(height//3 < y < height-100)

    def test_missing_product_pauses_without_tapping_an_ad_or_sign_in(self):
        self.ui.page, self.ui.no_products = "catalog", True
        with self.assertRaises(flow.WebStepBlocked):
            self.run_step("b2b")
        self.assertFalse(any("tap" in a for _, a in self.ui.actions))

    def test_stop_during_product_load_does_not_tap_again_on_continue(self):
        self.ui.page = "catalog"
        self.ui.interrupt = lambda: self.ui.page == "product"
        with self.assertRaises(flow.WebStepBlocked):
            self.run_step("b2b")
        self.ui.interrupt = None
        self.ui.stop.clear()
        self.ui.now += 1
        self.assertEqual(flow.resume_web_index(self.phone, self.ui.stop, self.state), 3)
        self.run_step("b2b")
        self.assertEqual(sum("tap" in a for _, a in self.ui.actions), 1)
        self.assertEqual(sum(a[-1] == "KEYCODE_BACK" for _, a in self.ui.actions), 1)

    def test_stop_during_view_does_not_replay_product_scrolls(self):
        self.ui.page = "catalog"
        self.ui.interrupt = lambda: self.state.web_browse_view_until is not None
        with self.assertRaises(flow.WebStepBlocked):
            self.run_step("b2b")
        scrolls = sum("swipe" in a for _, a in self.ui.actions)
        self.ui.interrupt = None
        self.ui.stop.clear()
        self.ui.now += 2
        self.run_step("b2b")
        self.assertEqual(sum("swipe" in a for _, a in self.ui.actions), scrolls)

    def test_back_is_not_repeated_when_confirmation_failed(self):
        self.ui.page, self.ui.lose_return_page = "catalog", True
        with self.assertRaises(flow.WebStepBlocked):
            self.run_step("b2b")
        self.ui.page, self.ui.lose_return_page = "catalog", False
        self.run_step("b2b")
        self.assertEqual(sum(a[-1] == "KEYCODE_BACK" for _, a in self.ui.actions), 1)

    def test_product_with_amazon_header_is_not_mistaken_for_home(self):
        self.ui.page = "product"
        self.assertEqual(flow._page(self.ui.screen()), "PRODUCT")

    def test_product_can_load_with_brand_and_rating_before_purchase_buttons(self):
        nodes = [self.ui.node("https://www.amazon.com/dp/DIFFERENT", 10, 30),
                 self.ui.node("Search Amazon", 10, 150),
                 self.ui.node("Sign in", 220, 110),
                 self.ui.node("Visit the Random Brand Store", 10, 220),
                 self.ui.node("An entirely different product", 10, 260),
                 self.ui.node("4.5 out of 5 stars", 10, 300)]
        self.assertEqual(flow._page(nodes), "PRODUCT")

    def test_address_and_price_regions_scale_with_each_phone(self):
        self.ui.height, self.ui.width = 2000, 1000
        nodes = [self.ui.node("https://www.amazon.com/", 10, 130, 400),
                 self.ui.node("$49.99", 40, 800)]
        self.assertTrue(flow._product_targets(nodes))

    def test_returned_catalogue_does_not_require_price_or_seasonal_text(self):
        nodes = [self.ui.node("https://www.amazon.com/", 10, 30, 250),
                 self.ui.node("Recommended for you", 20, 300),
                 self.ui.node("Household items", 20, 500)]
        self.assertTrue(flow._catalogue_page(nodes))

    def test_continue_after_back_does_not_repeat_swipes_or_back(self):
        self.ui.page = "catalog"
        self.run_step("b2b")
        actions = list(self.ui.actions)
        self.run_step("b2b")
        self.assertEqual(self.ui.actions, actions)
        self.assertEqual(flow.resume_web_index(self.phone, self.ui.stop, self.state), 4)

    def test_a_second_phone_does_not_inherit_first_phone_browse_flags(self):
        self.ui.page = "catalog"
        self.run_step("b2b")
        other = RegistrationState(flow_mode="reg_by_web")
        self.assertFalse(other.web_browse_tap_sent)
        self.assertFalse(other.web_browse_done)
        self.assertEqual(other.web_browse_home_scrolls, 0)

    def test_sign_in_on_explicit_foreign_origin_never_receives_input(self):
        nodes = [self.ui.node("https://example.org/", 10, 30),
                 self.ui.node("Search Amazon", 10, 150),
                 self.ui.node("Sign in", 220, 110)]
        with patch("amazon_android.web_reg_flow._visual", return_value=nodes):
            with self.assertRaises(flow.WebStepBlocked):
                self.run_step("b3")
        self.assertEqual(self.ui.actions, [])

    def test_home_does_not_keep_dragging_after_a_system_dialog_replaces_page(self):
        initial = self.ui.screen()
        dialog = [self.ui.node("System dialog", 20, 400)]
        with patch("amazon_android.web_reg_flow._visual", side_effect=lambda *_:
                   dialog if self.ui.actions else initial):
            with self.assertRaises(flow.WebStepBlocked):
                self.run_step("b2a")
        self.assertEqual(sum("swipe" in a for _, a in self.ui.actions), 1)

    def test_listing_ratings_and_cart_buttons_do_not_mean_product_page(self):
        self.ui.page = "catalog"
        nodes = self.ui.screen() + [self.ui.node("4.5 out of 5 stars", 10, 330),
                                   self.ui.node("Add to Cart", 10, 390)]
        self.assertFalse(flow._product_page(nodes))
        self.assertTrue(flow._product_targets(nodes))

    def test_product_specifications_remain_product_without_purchase_labels(self):
        nodes = [self.ui.node("https://www.amazon.com/dp/ANOTHER", 10, 30),
                 self.ui.node("Search Amazon", 10, 150),
                 self.ui.node("Sign in", 220, 110),
                 self.ui.node("Specifications", 10, 350),
                 self.ui.node("Material", 10, 420)]
        self.assertEqual(flow._page(nodes), "PRODUCT")
        self.assertFalse(flow._catalogue_page(nodes))

    def test_continue_observes_screenshot_instead_of_stale_native_auth_form(self):
        self.ui.page = "catalog"
        self.state.web_browse_home_done = True
        stale = [self.ui.node("Welcome to Amazon", 10, 130),
                 self.ui.node("Enter mobile number or email", 10, 180)]
        with patch("amazon_android.web_reg_flow._snapshot", return_value=stale):
            self.assertEqual(flow.resume_web_index(self.phone, self.ui.stop, self.state), 3)

    def test_tap_waits_for_product_content_to_replace_previous_catalogue(self):
        self.ui.page = "catalog"
        catalogue = self.ui.screen()
        screenshots = 0

        def delayed(*_):
            nonlocal screenshots
            screenshots += 1
            if self.ui.page == "product" and screenshots < 4:
                stale = [dict(n) for n in catalogue]
                stale[0]["text"] = "https://www.amazon.com/dp/LOADING"
                return stale
            return self.ui.screen()

        with patch("amazon_android.web_reg_flow._visual", side_effect=delayed), \
             patch("amazon_android.web_reg_flow.random.uniform", side_effect=lambda a,b:(a+b)/2):
            self.run_step("b2b")
        tap_time = next(t for t,a in self.ui.actions if "tap" in a)
        swipe_time = next(t for t,a in self.ui.actions if "swipe" in a)
        self.assertGreaterEqual(swipe_time-tap_time, 3.5)

    def test_continue_keeps_scrolled_catalogue_and_shifts_existing_forms(self):
        self.ui.page = "catalog"
        self.state.web_browse_home_done = True
        self.assertEqual(flow.resume_web_index(self.phone, self.ui.stop, self.state), 3)
        self.state.web_browse_done = True
        self.assertEqual(flow.resume_web_index(self.phone, self.ui.stop, self.state), 4)
        with patch("amazon_android.web_reg_flow._visual", return_value=[
                self.ui.node("Verify mobile number", 10, 130),
                self.ui.node("Enter security code", 10, 180)]):
            self.assertEqual(flow.resume_web_index(self.phone, self.ui.stop, self.state), 9)


if __name__ == "__main__":
    unittest.main()
