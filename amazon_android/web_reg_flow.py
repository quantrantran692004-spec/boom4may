"""Browser registration steps after a Swarmote Profile reaches Running."""
from __future__ import annotations

import io
import random
import re
import time
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

from . import ui_backend
from .cloud import CloudPhone, cloud_adb, cloud_screenshot
from .core import ToolError
from .otp import wait_for_new_otp
from .post_menu import AttemptDeadline, PostMenuStep, type_characters


_BOX = re.compile(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]")
_KEY_DELAY = 0.16
_AUTH_PAGES = {"PHONE", "PHONE_FILLED", "NEW", "NAME", "NAME_FILLED", "OTP", "OTP_FILLED"}


class WebStepBlocked(ToolError):
    """Pause this phone so Continue can inspect the live browser screen."""
    terminal = True


def _box(node):
    match = _BOX.fullmatch(node.get("bounds", ""))
    if not match:
        return None
    x1, y1, x2, y2 = map(int, match.groups())
    return (x1, y1, x2, y2) if x2 > x1 and y2 > y1 else None


def _visible(node):
    return node.get("visible-to-user") != "false" and node.get("enabled") != "false" and _box(node)


def _text(node):
    return (node.get("text") or node.get("content-desc") or "").strip()


def _native(phone):
    xml = ui_backend.read_tree(phone)
    if xml is None:
        dumped = cloud_adb(phone, "shell", "uiautomator", "dump", "/sdcard/window.xml",
                           timeout=7, check=False)
        if dumped.returncode:
            return []
        result = cloud_adb(phone, "shell", "cat", "/sdcard/window.xml",
                           timeout=6, check=False)
        xml = result.stdout if not result.returncode else ""
    try:
        return [dict(node.attrib) for node in ET.fromstring(xml).iter("node")]
    except ET.ParseError:
        return []


def _visual(phone, stop):
    if stop.is_set():
        raise WebStepBlocked("Đã dừng máy này")
    from .vision import ocr_nodes
    image = cloud_screenshot(phone, timeout=6)
    from PIL import Image
    with Image.open(io.BytesIO(image)) as source:
        picture = source.convert("RGB")
    nodes = ocr_nodes(image, stop=stop, remaining=AttemptDeadline(12).remaining)
    for node in nodes:
        node["_screen_width"] = picture.width
        node["_screen_height"] = picture.height
        node["_image"] = picture
    return nodes


def _snapshot(phone, stop):
    if stop.is_set():
        raise WebStepBlocked("Đã dừng máy này")
    native = _native(phone)
    if _page(native) != "UNKNOWN":
        return native
    return native + _visual(phone, stop)


def _find(nodes, label):
    wanted = label.casefold()
    found = [node for node in nodes if _visible(node) and
             (_text(node).casefold() == wanted or
              _text(node).casefold().startswith(wanted + " ") or
              _text(node).casefold().startswith(wanted + " ›"))]
    return found[0] if found else None


def _address_bar(nodes):
    """Find the browser URL field at the top, never a page's sign-in field."""
    height = next((n["_screen_height"] for n in nodes if "_screen_height" in n), 0)
    top = [node for node in nodes if _visible(node) and _box(node)[1] < max(110, height * .13)]
    urls = [node for node in top if _text(node).casefold().startswith(
        ("https://", "http://", "www."))]
    if urls:
        return min(urls, key=lambda node: _box(node)[1])
    fields = [node for node in top if "edittext" in node.get("class", "").casefold()]
    return min(fields, key=lambda node: _box(node)[1]) if fields else None


def _field(nodes, label):
    heading = _find(nodes, label)
    fields = [node for node in nodes if _visible(node) and
              "edittext" in node.get("class", "").casefold() and
              _box(node)[1] >= 65]
    if not fields:
        heading = next((node for node in nodes if node.get("vision") == "true" and
                        _visible(node) and _text(node).casefold() == label.casefold()), heading)
    if fields and heading is not None:
        edge = _box(heading)[3]
        below = [node for node in fields if edge - 12 <= _box(node)[1] <= edge + 115]
        if below:
            return min(below, key=lambda node: abs(_box(node)[1] - edge))
    if len(fields) == 1:
        return fields[0]
    if heading is None or heading.get("vision") != "true":
        return None
    left, _, _, bottom = _box(heading)
    width = heading.get("_screen_width", max(_box(node)[2] for node in nodes if _box(node)))
    height = heading.get("_screen_height", max(_box(node)[3] for node in nodes if _box(node)))
    bounds = (max(8, left - 8), bottom + 3, round(width * .90),
              bottom + 3 + max(38, round(height * .05)))
    if bounds[2] <= bounds[0]:
        return None
    contained = [node for node in nodes if node is not heading and node.get("vision") == "true"
                 and _box(node) and bounds[0] <= _box(node)[0] and
                 _box(node)[2] <= bounds[2] and bounds[1] <= _box(node)[1] and
                 _box(node)[3] <= bounds[3]]
    contained.sort(key=lambda node: _box(node)[0])
    value = " ".join(_text(node) for node in contained)
    image = heading.get("_image")
    if not value and image is not None:
        from .vision import _field_is_blank
        x1, y1, x2, y2 = bounds
        inset = max(12, round(width * .04))
        if not _field_is_blank(image, (x1 + inset, y1 + 3, x2 - inset, y2 - 3)):
            return None
    x1, y1, x2, y2 = bounds
    return {"text": value, "class": "android.widget.EditText", "vision": "true",
            "bounds": f"[{x1},{y1}][{x2},{y2}]", "visible-to-user": "true"}


def _amazon_url(nodes):
    address = _address_bar(nodes)
    value = _text(address).lower() if address else ""
    if not value.startswith(("https://", "http://")):
        value = "https://" + value
    parsed = urlsplit(value)
    host = parsed.hostname or ""
    return parsed if host == "amazon.com" or host.endswith(".amazon.com") else None


def _browse_body(nodes):
    height = next((n["_screen_height"] for n in nodes if "_screen_height" in n), 0)
    chrome = {"", "search amazon", "sign in", "sign in ›", "loading", "loading..."}
    return tuple(sorted(_text(n).casefold() for n in nodes if _visible(n) and
                        _box(n)[1] > max(110, height * .20) and
                        _text(n).casefold() not in chrome and
                        not _text(n).casefold().startswith(("https://", "http://"))))


def _product_page(nodes):
    """Do not confuse listing ratings or a shared header with product detail."""
    url = _amazon_url(nodes)
    if _address_bar(nodes) is not None and url is None:
        return False
    body = _browse_body(nodes)
    if url and re.search(r"/(?:dp|gp/product)/", url.path):
        # Specifications/description may replace all purchase labels on scroll.
        # b2b additionally checks that the old catalogue body has been replaced.
        return bool(body)
    if url and url.path in {"", "/", "/s", "/gp/aw/h.html"}:
        return False
    detail = any(label in {"about this item", "product details"} for label in body)
    brand = any(("visit the " in label and " store" in label) or label.startswith("brand:")
                for label in body)
    rating = any("out of 5 stars" in label for label in body)
    return bool((detail or (brand and rating)) and
                (url or _find(nodes, "Search Amazon") is not None))


def _product_targets(nodes):
    """Current price/deal anchors, independent of product names and campaigns."""
    if _amazon_url(nodes) is None or _product_page(nodes):
        return []
    height = next((n["_screen_height"] for n in nodes if "_screen_height" in n), 0)
    if not height:
        return []
    prices, deals = [], []
    for node in nodes:
        if not _visible(node):
            continue
        x1, y1, x2, y2 = _box(node)
        width = node.get("_screen_width", 0)
        if y1 < height * .22 or y2 > height * .86 or x1 < 0 or x2 > width:
            continue
        label = _text(node).strip()
        if re.match(r"^(?:US\s*)?\$\s*\d", label, re.I):
            prices.append(node)
        elif re.fullmatch(r"\d{1,2}\s*%\s*off", label, re.I):
            deals.append(node)
    return prices or deals


def _catalogue_page(nodes):
    url = _amazon_url(nodes)
    if url and re.search(r"/(?:dp|gp/product)/", url.path):
        return False
    page = _page(nodes)
    if page in _AUTH_PAGES or page in {"PRODUCT", "BROWSER"}:
        return False
    if page == "AMAZON_HOME" or _product_targets(nodes):
        return True
    if url is None or url.path not in {"", "/", "/s", "/gp/aw/h.html"}:
        return False
    height = next((n["_screen_height"] for n in nodes if "_screen_height" in n), 0)
    return bool(height and any(_visible(n) and _box(n)[1] > height * .22 and
                _text(n).casefold() not in {"", "loading", "loading...", "sign in", "google"}
                for n in nodes))


def _browse_wait(stop, until):
    while True:
        if stop.is_set():
            raise WebStepBlocked("Đã dừng máy này")
        remaining = until - time.monotonic()
        if remaining <= 0:
            return
        if stop.wait(min(.25, remaining)):
            raise WebStepBlocked("Đã dừng máy này")


def _wait_visual(phone, stop, predicate, label, seconds=40):
    until = time.monotonic() + seconds
    failures = 0
    while time.monotonic() < until:
        if stop.is_set():
            raise WebStepBlocked("Đã dừng máy này")
        try:
            nodes = _visual(phone, stop)
            failures = 0
            if predicate(nodes):
                return nodes
        except ToolError:
            failures += 1
            if failures >= 3:
                raise WebStepBlocked("Không đọc được màn web; kiểm tra rồi Tiếp tục")
        if stop.wait(.5):
            raise WebStepBlocked("Đã dừng máy này")
    raise WebStepBlocked(f"Chưa thấy {label}; kiểm tra màn rồi Tiếp tục")


def _slow_drag(phone, nodes, stop, *, down=True):
    if stop.is_set():
        raise WebStepBlocked("Đã dừng máy này")
    size = next((n for n in nodes if "_screen_width" in n and "_screen_height" in n), None)
    if size is None:
        raise WebStepBlocked("Chưa xác định được kích thước màn Browser")
    width, height = size["_screen_width"], size["_screen_height"]
    x = round(width * random.uniform(.46, .60))
    top, bottom = round(height * random.uniform(.38, .44)), round(height * random.uniform(.74, .80))
    start, end = (bottom, top) if down else (top, bottom)
    cloud_adb(phone, "shell", "input", "swipe", str(x), str(start), str(x), str(end),
              str(random.randint(1600, 2100)), timeout=7)


def _page(nodes):
    # An explicit foreign URL takes priority over Amazon-like page text.
    if _address_bar(nodes) is not None and _amazon_url(nodes) is None:
        return "BROWSER"
    labels = " ".join(_text(node).casefold() for node in nodes if _visible(node))
    if "verify mobile number" in labels and "enter security code" in labels:
        field = _field(nodes, "Enter security code")
        digits = re.sub(r"\D", "", _text(field)) if field else ""
        return "OTP_FILLED" if len(digits) == 6 else "OTP"
    if "first and last name" in labels and "create account" in labels:
        field = _field(nodes, "First and last name")
        return "NAME_FILLED" if field and _text(field) else "NAME"
    if "looks like you're new to amazon" in labels or "proceed to create an account" in labels:
        return "NEW"
    if "enter mobile number or email" in labels and "welcome to amazon" in labels:
        field = _field(nodes, "Enter mobile number or email")
        return "PHONE_FILLED" if field and re.search(r"\d{7,}", _text(field)) else "PHONE"
    if _product_page(nodes):
        return "PRODUCT"
    if "search amazon" in labels and "sign in" in labels:
        return "AMAZON_HOME"
    if "google" in labels or "www.google.com" in labels:
        return "BROWSER"
    if "browser" in labels and ("play store" in labels or "app store" in labels):
        return "HOME"
    return "UNKNOWN"


def _wait_page(phone, stop, wanted, label, seconds=45):
    until = time.monotonic() + seconds
    failures = 0
    while time.monotonic() < until:
        if stop.is_set():
            raise WebStepBlocked("Đã dừng máy này")
        try:
            nodes = _snapshot(phone, stop)
            if _page(nodes) not in wanted:
                visual = _visual(phone, stop)
                if _page(visual) in wanted:
                    return visual
            failures = 0
        except ToolError:
            failures += 1
            if failures >= 3:
                raise WebStepBlocked("Không đọc được màn Browser; kiểm tra máy rồi Tiếp tục")
            stop.wait(.5)
            continue
        if _page(nodes) in wanted:
            return nodes
        stop.wait(.5)
    raise WebStepBlocked(f"Chưa thấy {label}; kiểm tra màn rồi bấm Tiếp tục")


def _target(phone, nodes, stop, label):
    target = _find(nodes, label)
    for attempt in range(2):
        if target is not None:
            break
        if attempt and stop.wait(.35):
            raise WebStepBlocked("Đã dừng máy này")
        target = _find(_visual(phone, stop), label)
    if target is None:
        raise WebStepBlocked(f"Chưa thấy nút {label}; kiểm tra màn rồi Tiếp tục")
    return target


def _tap(phone, node):
    bounds = _box(node)
    if bounds is None:
        raise WebStepBlocked("Không xác định được vùng chạm trên màn hiện tại")
    x1, y1, x2, y2 = bounds
    cloud_adb(phone, "shell", "input", "tap", str((x1 + x2) // 2),
              str((y1 + y2) // 2), timeout=7)


def _account(job):
    if job.account is None or not job.account.phone or not job.account.full_name or not job.account.otp_url:
        raise WebStepBlocked("Máy này cần SĐT, tên và URL OTP đúng hàng; nhập rồi bấm Tiếp tục")
    return job.account


def _type_field(phone, nodes, stop, label, value):
    field = _field(nodes, label)
    if field is None:
        nodes = nodes + _visual(phone, stop)
        field = _field(nodes, label)
    if field is None:
        raise WebStepBlocked(f"Chưa thấy ô {label}; kiểm tra màn rồi Tiếp tục")
    current = _text(field)
    if current == value:
        return
    if field.get("vision") == "true" and current:
        raise WebStepBlocked(f"OCR chưa xác nhận đủ ô {label}; kiểm tra rồi Tiếp tục")
    if current and not value.startswith(current):
        raise WebStepBlocked(f"Ô {label} có nội dung khác hàng máy; sửa trên máy rồi Tiếp tục")
    _tap(phone, field)
    if current:
        cloud_adb(phone, "shell", "input", "keyevent", "KEYCODE_MOVE_END", timeout=5)
    try:
        type_characters(phone, value[len(current):], AttemptDeadline(90), stop,
                        key_delay=_KEY_DELAY)
    except ToolError as exc:
        fresh = _snapshot(phone, stop)
        observed = _field(fresh, label)
        if observed is None or _text(observed) != value:
            raise WebStepBlocked(f"Gõ ô {label} chưa chắc chắn; kiểm tra rồi Tiếp tục") from exc
    if stop.wait(.35):
        raise WebStepBlocked("Đã dừng khi đang chờ ký tự cuối")


def resume_web_index(phone, stop, state):
    """Use the live page when Continue follows a manual repair."""
    nodes = _visual(phone, stop)
    page = _page(nodes)
    mapping = {"HOME": 0, "PHONE": 5, "PHONE_FILLED": 6, "NEW": 6,
               "NAME": 7, "NAME_FILLED": 8, "OTP": 9, "OTP_FILLED": 10}
    if page in mapping:
        return mapping[page]
    if state.web_create_sent:
        return 10
    if state.web_browse_done:
        return 4  # b3 locates Sign in even when Back restored a scrolled page.
    if state.web_browse_tap_sent or page == "PRODUCT" or state.web_browse_home_done:
        return 3
    if page == "AMAZON_HOME" or state.web_browse_home_ready:
        return 2
    if page == "BROWSER":
        return 1
    raise WebStepBlocked("Màn Browser chưa khớp b1–b9; kiểm tra rồi Tiếp tục")


def build_web_reg_steps(phone, state, on_otp=lambda _code: None,
                        on_status=lambda _status: None):
    """Web b1–b9, including b2a/b2b browsing before Sign in."""
    def guarded(action):
        def run(job, deadline, stop):
            try:
                action(job, deadline, stop)
            except WebStepBlocked:
                raise
            except Exception as exc:
                reason = str(exc) if isinstance(exc, ToolError) else type(exc).__name__
                raise WebStepBlocked(reason) from exc
        return run

    def b1(job, deadline, stop):
        nodes = _snapshot(phone, stop)
        if _page(nodes) in {"BROWSER", "AMAZON_HOME", "PHONE", "PHONE_FILLED",
                            "NEW", "NAME", "NAME_FILLED", "OTP", "OTP_FILLED"}:
            return  # Browser may already be open after a manual action.
        if _page(nodes) != "HOME":
            raise WebStepBlocked("Chưa thấy màn chính và biểu tượng Browser")
        browser = _target(phone, nodes, stop, "Browser")
        if browser.get("vision") == "true":
            x1, y1, x2, _ = _box(browser)
            icon_y = max(10, y1 - round(browser["_screen_width"] * .08))
            cloud_adb(phone, "shell", "input", "tap", str((x1 + x2) // 2),
                      str(icon_y), timeout=7)
        else:
            _tap(phone, browser)
        _wait_page(phone, stop, {"BROWSER", "AMAZON_HOME", "PHONE", "PHONE_FILLED"},
                   "Browser", seconds=35)

    def b2(job, deadline, stop):
        nodes = _visual(phone, stop)
        if _page(nodes) in {"AMAZON_HOME", "PHONE", "PHONE_FILLED", "NEW",
                            "NAME", "NAME_FILLED", "OTP", "OTP_FILLED"}:
            return
        address = _address_bar(nodes)
        if address is None:
            address = _address_bar(_native(phone))
        if address is None:
            raise WebStepBlocked("Chưa thấy thanh địa chỉ Browser")
        _tap(phone, address)
        current = _text(address)
        selected = cloud_adb(phone, "shell", "input", "keycombination",
                             "CTRL_LEFT", "A", timeout=6, check=False)
        if selected.returncode == 0:
            cloud_adb(phone, "shell", "input", "keyevent", "KEYCODE_DEL", timeout=6)
        # OCR sees only the visible prefix of a long URL. If Select All was
        # unsupported or the URL is still visible, clear a bounded long URL.
        remaining = _address_bar(_visual(phone, stop))
        if selected.returncode or (remaining is not None and _text(remaining).casefold().startswith(
                ("https://", "http://", "www."))):
            deletes = min(512, max(256, len(current) + 256))
            commands = ("input keyevent KEYCODE_MOVE_END\n" +
                        "input keyevent KEYCODE_DEL\n" * deletes)
            cloud_adb(phone, "shell", input_text=commands, timeout=45)
        type_characters(phone, "amazon.com", AttemptDeadline(90), stop,
                        key_delay=_KEY_DELAY)
        if stop.wait(.35):
            raise WebStepBlocked("Đã dừng trước khi mở amazon.com")
        cloud_adb(phone, "shell", "input", "keyevent", "KEYCODE_ENTER", timeout=6)

    def b2a(job, deadline, stop):
        if state.web_browse_home_done or state.web_browse_tap_sent:
            return
        if not state.web_browse_home_ready:
            nodes = _wait_visual(phone, stop, lambda n: _page(n) == "AMAZON_HOME" or
                                 _page(n) in _AUTH_PAGES, "nội dung trang chủ Amazon")
            if _page(nodes) in _AUTH_PAGES:
                return
            state.web_browse_home_ready = True
        else:
            nodes = _wait_visual(phone, stop, _catalogue_page, "danh sách sản phẩm Amazon")
        while state.web_browse_home_scrolls < 6:
            if state.web_browse_home_scrolls >= 3 and _product_targets(nodes):
                state.web_browse_home_done = True
                return
            # Mark before dispatch: a transport timeout must not replay a drag.
            state.web_browse_home_scrolls += 1
            _slow_drag(phone, nodes, stop)
            _browse_wait(stop, time.monotonic() + random.uniform(.7, 1.1))
            nodes = _wait_visual(phone, stop, _catalogue_page,
                                 "nội dung Amazon sau cuộn", seconds=15)
        if not _product_targets(nodes):
            raise WebStepBlocked("Chưa thấy sản phẩm đang hiện sau cuộn; kiểm tra rồi Tiếp tục")
        state.web_browse_home_done = True

    def b2b(job, deadline, stop):
        if state.web_browse_done:
            return
        if not state.web_browse_tap_sent:
            nodes = _wait_visual(phone, stop, lambda n: bool(_product_targets(n)) or
                                 _product_page(n) or _page(n) in _AUTH_PAGES,
                                 "sản phẩm đang hiện", seconds=20)
            if _page(nodes) in _AUTH_PAGES:
                return
            if not _product_page(nodes):
                target = random.choice(_product_targets(nodes))
                state.web_browse_source_body = _browse_body(nodes)
                state.web_browse_tap_sent = True
                _tap(phone, target)
                state.web_browse_load_until = time.monotonic() + random.uniform(2, 3)
            else:
                state.web_browse_tap_sent = True
                state.web_browse_load_until = time.monotonic() + random.uniform(2, 3)
        if not state.web_browse_back_sent:
            def product_ready(nodes):
                return _product_page(nodes) and (state.web_browse_product_seen or
                       not state.web_browse_source_body or
                       _browse_body(nodes) != state.web_browse_source_body)
            if state.web_browse_load_until is None:
                # A failed tap may already have arrived. Confirm it, never tap again blindly.
                nodes = _wait_visual(phone, stop, product_ready, "trang chi tiết sản phẩm")
                state.web_browse_load_until = time.monotonic() + random.uniform(2, 3)
            _browse_wait(stop, state.web_browse_load_until)
            nodes = _wait_visual(phone, stop, product_ready, "nội dung chi tiết sản phẩm")
            state.web_browse_product_seen = True
            while state.web_browse_product_scrolls < 2:
                state.web_browse_product_scrolls += 1
                _slow_drag(phone, nodes, stop)
                if state.web_browse_product_scrolls == 2:
                    state.web_browse_view_until = time.monotonic() + random.uniform(4, 5)
                else:
                    _browse_wait(stop, time.monotonic() + random.uniform(.7, 1.1))
                nodes = _visual(phone, stop)
                if not _product_page(nodes):
                    raise WebStepBlocked("Màn đã đổi khi xem sản phẩm; kiểm tra rồi Tiếp tục")
            if state.web_browse_view_until is None:
                state.web_browse_view_until = time.monotonic() + random.uniform(4, 5)
            _browse_wait(stop, state.web_browse_view_until)
            state.web_browse_back_sent = True
            cloud_adb(phone, "shell", "input", "keyevent", "KEYCODE_BACK", timeout=6)
        _wait_visual(phone, stop, _catalogue_page, "trang danh sách sau Back", seconds=25)
        state.web_browse_done = True

    def b3(job, deadline, stop):
        until = time.monotonic() + 50
        read_failures = 0
        while time.monotonic() < until:
            if stop.is_set():
                raise WebStepBlocked("Đã dừng máy này")
            try:
                # Tap only what the current screenshot shows. Android's native
                # tree may still describe Amazon while Google is on screen.
                nodes = _visual(phone, stop)
                read_failures = 0
            except ToolError:
                read_failures += 1
                if read_failures >= 3:
                    raise WebStepBlocked("Không chụp được màn Browser; kiểm tra rồi Tiếp tục")
                stop.wait(.5)
                continue
            if _page(nodes) in {"PHONE", "PHONE_FILLED", "NEW", "NAME",
                                "NAME_FILLED", "OTP", "OTP_FILLED"}:
                return
            sign_in = _find(nodes, "Sign in")
            amazon = _find(nodes, "Search Amazon") is not None
            if sign_in is not None and amazon and _page(nodes) == "AMAZON_HOME":
                _tap(phone, sign_in)
                return
            if state.web_browse_done and _catalogue_page(nodes):
                if state.web_browse_return_scrolls >= 12:
                    raise WebStepBlocked("Chưa thấy Sign in sau khi cuộn lên; kiểm tra rồi Tiếp tục")
                state.web_browse_return_scrolls += 1
                _slow_drag(phone, nodes, stop, down=False)
                _browse_wait(stop, time.monotonic() + .5)
            stop.wait(.5)
        raise WebStepBlocked("Chưa thấy nút Sign in trên Amazon; kiểm tra màn rồi Tiếp tục")

    def b4(job, deadline, stop):
        _account(job)
        from .account_flow import _national_phone
        value = _national_phone(job)
        nodes = _wait_page(phone, stop, {"PHONE", "PHONE_FILLED", "NEW", "NAME",
                                         "NAME_FILLED", "OTP", "OTP_FILLED"},
                           "ô SĐT", seconds=45)
        if _page(nodes) in {"PHONE", "PHONE_FILLED"}:
            _type_field(phone, nodes, stop, "Enter mobile number or email", value)

    def b5(job, deadline, stop):
        _account(job)
        nodes = _wait_page(phone, stop, {"PHONE", "PHONE_FILLED", "NEW", "NAME",
                                         "NAME_FILLED", "OTP", "OTP_FILLED"},
                           "nút vàng Continue", seconds=30)
        if _page(nodes) in {"PHONE", "PHONE_FILLED"}:
            _tap(phone, _target(phone, nodes, stop, "Continue"))
            nodes = _wait_page(phone, stop, {"NEW", "NAME", "NAME_FILLED", "OTP", "OTP_FILLED"},
                               "màn tạo tài khoản", seconds=45)
        if _page(nodes) == "NEW":
            _tap(phone, _target(phone, nodes, stop, "Proceed to create an account"))
            _wait_page(phone, stop, {"NAME", "NAME_FILLED", "OTP", "OTP_FILLED"},
                       "ô nhập tên", seconds=45)

    def b6(job, deadline, stop):
        data = _account(job)
        nodes = _wait_page(phone, stop, {"NAME", "NAME_FILLED", "OTP", "OTP_FILLED"},
                           "ô nhập tên", seconds=40)
        if _page(nodes) in {"NAME", "NAME_FILLED"}:
            _type_field(phone, nodes, stop, "First and last name", data.full_name)

    def b7(job, deadline, stop):
        _account(job)
        nodes = _wait_page(phone, stop, {"NAME", "NAME_FILLED", "OTP", "OTP_FILLED"},
                           "nút vàng Continue dưới tên", seconds=30)
        if _page(nodes) in {"NAME", "NAME_FILLED"}:
            visual = _visual(phone, stop)
            keyboard = any(_text(node).casefold() in {"?123", "? 123"} and
                           _visible(node) for node in visual)
            keyboard = keyboard or any("inputmethod" in node.get("package", "").casefold()
                                       and _visible(node) for node in nodes)
            if keyboard:
                cloud_adb(phone, "shell", "input", "keyevent", "KEYCODE_BACK", timeout=6)
                if stop.wait(.4):
                    raise WebStepBlocked("Đã dừng sau khi ẩn bàn phím")
                nodes = _snapshot(phone, stop)
                visual = _visual(phone, stop)
            button = _target(phone, visual, stop, "Continue")
            _tap(phone, button)
            state.web_sms_requested_at = time.monotonic()

    def b8(job, deadline, stop):
        data = _account(job)
        nodes = _wait_page(phone, stop, {"OTP", "OTP_FILLED"}, "ô OTP", seconds=45)
        field = _field(nodes, "Enter security code")
        if field is None:
            nodes = _visual(phone, stop)
            field = _field(nodes, "Enter security code")
        if field is None:
            raise WebStepBlocked("Chưa thấy ô nhập OTP; kiểm tra màn rồi Tiếp tục")
        current = re.sub(r"\D", "", _text(field)) if field else ""
        if len(current) == 6:
            state.code = current
        else:
            _tap(phone, field)
            if state.web_sms_requested_at is None:
                state.web_sms_requested_at = time.monotonic()
            on_status("Đang chờ mã")
            if not state.code:
                state.code = data.browser_otp or wait_for_new_otp(
                    data.otp_url, None, timeout=60, stop=stop,
                    not_before=state.web_sms_requested_at + 4)
            if not re.fullmatch(r"\d{6}", state.code):
                raise WebStepBlocked("OTP chưa đủ sáu số; kiểm tra rồi Tiếp tục")
            fresh = _snapshot(phone, stop)
            if _page(fresh) not in {"OTP", "OTP_FILLED"}:
                fresh = _visual(phone, stop)
            _type_field(phone, fresh, stop, "Enter security code", state.code)
        on_otp(state.code)
        on_status("Đã nhập mã")

    def b9(job, deadline, stop):
        if state.web_create_sent:
            return
        nodes = _wait_page(phone, stop, {"OTP", "OTP_FILLED"},
                           "nút vàng Create your Amazon account", seconds=30)
        # The user's target is the yellow button itself. Do not require a
        # particular next page before completing this instructed step.
        _tap(phone, _target(phone, nodes, stop, "Create your Amazon account"))
        state.web_create_sent = True

    names = ("b1 mở Browser", "b2 nhập amazon.com",
             "b2a cuộn chậm xem hàng", "b2b xem sản phẩm ngẫu nhiên", "b3 bấm Sign in",
             "b4 nhập SĐT", "b5 xác nhận SĐT và Proceed", "b6 nhập tên",
             "b7 xác nhận tên", "b8 nhập OTP", "b9 bấm nút vàng tạo tài khoản")
    actions = (b1, b2, b2a, b2b, b3, b4, b5, b6, b7, b8, b9)
    return tuple(PostMenuStep(name, guarded(action)) for name, action in zip(names, actions))
