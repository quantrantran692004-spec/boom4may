"""Browser registration steps after a Swarmote Profile reaches Running."""
from __future__ import annotations

import io
import random
import re
import threading
import time
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

from . import ui_backend
from .account_flow import _clear_name_input, _same_name
from .cloud import CloudPhone, cloud_adb, cloud_screenshot
from .core import ToolError
from .otp import wait_for_new_otp
from .post_menu import AttemptDeadline, PostMenuStep, type_characters
from .settings import LOGIN_BY_WEB


_BOX = re.compile(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]")
_KEY_DELAY = 0.16
_AUTH_PAGES = {"PHONE", "PHONE_FILLED", "NEW", "NAME", "NAME_FILLED", "OTP", "OTP_FILLED"}
_post_product_lock = threading.Lock()
_post_products: dict[str, dict[str, int]] = {}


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


def _blocking_overlay(nodes):
    labels = (_text(n).casefold() for n in nodes if _visible(n))
    return any(label in {"system dialog", "permission", "allow access", "not now",
                         "open with", "choose an app", "captcha"} or
               label.startswith(("allow browser to ", "are you a robot", "verify you are human"))
               for label in labels)


def _product_page(nodes):
    """Do not confuse listing ratings or a shared header with product detail."""
    if _blocking_overlay(nodes):
        return False
    url = _amazon_url(nodes)
    if _address_bar(nodes) is not None and url is None:
        return False
    body = _browse_body(nodes)
    detail = any(label in {"about this item", "product details", "specifications",
                           "product information", "technical details"} for label in body)
    brand = any(("visit the " in label and " store" in label) or label.startswith("brand:")
                for label in body)
    rating = any("out of 5 stars" in label for label in body)
    if url and re.search(r"/(?:dp|gp/product|gp/aw/d)/", url.path):
        return bool(detail or (brand and rating))
    if url and url.path in {"", "/", "/s", "/gp/aw/h.html"}:
        return False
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
    if url and re.search(r"/(?:dp|gp/product|gp/aw/d)/", url.path):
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


def _post_storefront(nodes):
    """Require the live Amazon storefront after Create before browsing."""
    url = _amazon_url(nodes)
    return bool(not _blocking_overlay(nodes) and
                url and url.path in {"", "/", "/s", "/gp/aw/h.html"} and
                _find(nodes, "Search Amazon") and _catalogue_page(nodes) and
                _page(nodes) not in _AUTH_PAGES)


def _post_product_key(nodes):
    key = _post_product_url_key(nodes)
    return key if key and _product_page(nodes) else ""


def _post_product_url_key(nodes):
    url = _amazon_url(nodes)
    if not url:
        return ""
    match = re.search(r"/(?:dp|gp/product|gp/aw/d)/([A-Za-z0-9]{10})(?:/|$)",
                      url.path, re.I)
    return match.group(1).upper() if match else ""


def _post_product_for_address(nodes, state):
    if _post_product_url_key(nodes) == state.web_post_product_key:
        return True
    if _address_bar(nodes) is not None:
        return False
    body = _browse_body(nodes)
    return any(label in {"about this item", "product details", "specifications",
                         "product information", "technical details"} for label in body)


def _reserve_post_product(job, state, key):
    with _post_product_lock:
        products = _post_products.setdefault(job.batch_id, {})
        owner = products.get(key)
        if owner is not None and owner != job.index:
            return False
        products[key] = job.index
        state.web_post_product_key = key
        return True


def _web_address_target(nodes, number, prefix=""):
    """Find only the text or field named by the circled Browser step."""
    if number == 10:
        deliveries = [n for n in nodes if _visible(n) and
                      re.search(r"\bdeliver(?:ing)? to\b", _text(n), re.I)]
        updates = [n for n in nodes if _visible(n) and
                   re.search(r"\bupdate(?: location)?\b", _text(n), re.I)]
        matches = []
        for delivery in deliveries:
            _, y1, _, y2 = _box(delivery)
            nearby = [update for update in updates if
                      abs((_box(update)[1] + _box(update)[3]) // 2 -
                          (y1 + y2) // 2) <= max(40, y2 - y1)]
            if nearby:
                # When OCR splits the bar, tap the explicit Update link.
                matches.append(min(nearby, key=lambda n:
                                   abs(_box(n)[1] + _box(n)[3] - y1 - y2)))
        return matches[0] if len({n["bounds"] for n in matches}) == 1 else None
    if number == 11:
        # The card in the supplied image OCRs as "Manage address" + "Books".
        return _find(nodes, "Manage address")
    if number == 12:
        return _find(nodes, "Add a new address")
    if number == 13:
        return _find(nodes, "Enter an address manually")
    if number == 14:
        return (_find(nodes, "Street address or P.O. Box") or
                _find(nodes, "Street address or PO Box"))
    if number == 15 and prefix:
        street = _find(nodes, "Street address")
        below = _box(street)[3] if street else 0
        candidates = [n for n in nodes if _visible(n) and _box(n)[1] > below and
                      re.match(rf"^{re.escape(prefix)}\d{{0,3}}\s+\S.*[A-Za-z]",
                               _text(n), re.I)]
        return random.choice(candidates) if candidates else None
    if number == 16:
        label = _find(nodes, "Make this my default address")
        if label is None:
            return None
        x1, y1, _, y2 = _box(label)
        x, y = x1 - 19, (y1 + y2) // 2
        return {"bounds": f"[{x-1},{y-1}][{x+1},{y+1}]"} if x >= 12 else None
    if number == 17:
        return _find(nodes, "Add address")
    return None


def _web_default_checked(nodes):
    """Read only the square beside the current label; no page classification."""
    label = _find(nodes, "Make this my default address")
    image = next((n.get("_image") for n in nodes if n.get("_image") is not None), None)
    if label is None or image is None:
        return None
    x1, y1, _, y2 = _box(label)
    left, right = max(0, x1 - 39), min(image.width, x1 - 16)
    top, bottom = max(0, y1), min(image.height, y2)
    if right <= left or bottom <= top:
        return None
    blue = total = 0
    for y in range(top, bottom):
        for x in range(left, right):
            red, green, value = image.getpixel((x, y))
            total += 1
            blue += bool(value > red + 30 and value > green + 10 and
                         20 < red < 130 and 70 < green < 180)
    return blue / total >= .08


def _web_prefix_visible(nodes, prefix):
    street = _find(nodes, "Street address")
    if street is None:
        return False
    bottom = _box(street)[3]
    return any(_visible(n) and _text(n) == prefix and
               bottom <= _box(n)[1] <= bottom + 150 for n in nodes)


def _web_address_read(phone, stop):
    nodes = _visual(phone, stop)
    if _address_bar(nodes) is not None and _amazon_url(nodes) is None:
        raise WebStepBlocked("Browser đang ở URL ngoài Amazon; giữ bước địa chỉ")
    if _blocking_overlay(nodes):
        raise WebStepBlocked("Hộp thoại đang che trang địa chỉ; kiểm tra rồi Tiếp tục")
    return nodes


def _web_address_wait(phone, stop, number, *, prefix="", seconds=35):
    until = time.monotonic() + seconds
    while time.monotonic() < until:
        nodes = _web_address_read(phone, stop)
        target = _web_address_target(nodes, number, prefix)
        if target is not None:
            return target
        if stop.wait(.5):
            raise WebStepBlocked("Đã dừng máy này")
    raise WebStepBlocked(f"b{number}: chưa thấy chữ/ô cần bấm; kiểm tra rồi Tiếp tục")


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


def _slow_drag(phone, nodes, stop, *, down=True, on_dispatch=None):
    if stop.is_set():
        raise WebStepBlocked("Đã dừng máy này")
    size = next((n for n in nodes if "_screen_width" in n and "_screen_height" in n), None)
    if size is None:
        raise WebStepBlocked("Chưa xác định được kích thước màn Browser")
    width, height = size["_screen_width"], size["_screen_height"]
    x = round(width * random.uniform(.46, .60))
    top, bottom = round(height * random.uniform(.38, .44)), round(height * random.uniform(.74, .80))
    start, end = (bottom, top) if down else (top, bottom)
    if on_dispatch is not None:
        on_dispatch()  # The following transport may time out after delivery.
    cloud_adb(phone, "shell", "input", "swipe", str(x), str(start), str(x), str(end),
              str(random.randint(1600, 2100)), timeout=7)


def _page(nodes):
    # An explicit foreign URL takes priority over Amazon-like page text.
    if _address_bar(nodes) is not None and _amazon_url(nodes) is None:
        return "BROWSER"
    labels = " ".join(_text(node).casefold() for node in nodes if _visible(node))
    otp_label = _otp_label(nodes)
    if otp_label and (field := _field(nodes, otp_label)) is not None:
        digits = re.sub(r"\D", "", _text(field)) if field else ""
        return "OTP_FILLED" if len(digits) == 6 else "OTP"
    if "first and last name" in labels and (
            "create account" in labels or _field(nodes, "First and last name") is not None):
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


def _otp_label(nodes):
    for label in ("Enter security code", "Enter OTP", "Enter verification code"):
        if _find(nodes, label) is not None:
            return label
    return None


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


def _login_submit_target(phone, nodes, stop, code):
    """Select one OTP submit control below the code field, never a sign-in header."""
    for attempt in range(3):
        label = _otp_label(nodes)
        field = _field(nodes, label) if label else None
        visible_code = re.sub(r"\D", "", _text(field)) if field else ""
        if field is not None and (len(visible_code) == 6 or re.fullmatch(r"\d{6}", code)):
            bottom = _box(field)[3]
            matches = [node for node in nodes if _visible(node) and
                       _box(node)[1] >= bottom and
                       _text(node).casefold() in {"sign in", "verify", "verify mobile number",
                                                  "continue", "submit code"}]
            if len(matches) == 1:
                return matches[0]
            if len(matches) > 1:
                raise WebStepBlocked("Có nhiều nút xác minh OTP; kiểm tra rồi Tiếp tục")
        if attempt < 2:
            nodes = _visual(phone, stop)
    raise WebStepBlocked("Chưa thấy một nút xác minh dưới OTP đã nhập; kiểm tra rồi Tiếp tục")


def _tap(phone, node):
    bounds = _box(node)
    if bounds is None:
        raise WebStepBlocked("Không xác định được vùng chạm trên màn hiện tại")
    x1, y1, x2, y2 = bounds
    cloud_adb(phone, "shell", "input", "tap", str((x1 + x2) // 2),
              str((y1 + y2) // 2), timeout=7)


def _account(job, *, require_name=True):
    if (job.account is None or not job.account.phone or not job.account.otp_url or
            require_name and not job.account.full_name):
        required = "SĐT, tên và URL OTP" if require_name else "SĐT và URL OTP"
        raise WebStepBlocked(f"Máy này cần {required} đúng hàng; nhập rồi bấm Tiếp tục")
    return job.account


def _type_field(phone, nodes, stop, label, value, *, state=None):
    field = _field(nodes, label)
    if field is None:
        nodes = nodes + _visual(phone, stop)
        field = _field(nodes, label)
    if field is None:
        raise WebStepBlocked(f"Chưa thấy ô {label}; kiểm tra màn rồi Tiếp tục")
    current = _text(field)
    name = label == "First and last name"
    if current == value or name and (_same_name(current, value) or
            field.get("vision") == "true" and state is not None and state.name_input_value == value):
        return
    if not name and field.get("vision") == "true" and current:
        raise WebStepBlocked(f"OCR chưa xác nhận đủ ô {label}; kiểm tra rồi Tiếp tục")
    if not name and current and not value.startswith(current):
        raise WebStepBlocked(f"Ô {label} có nội dung khác hàng máy; sửa trên máy rồi Tiếp tục")
    _tap(phone, field)
    if name and current:
        _clear_name_input(phone, AttemptDeadline(30))
        current = ""
    elif current:
        cloud_adb(phone, "shell", "input", "keyevent", "KEYCODE_MOVE_END", timeout=5)
    try:
        type_characters(phone, value[len(current):], AttemptDeadline(90), stop,
                        key_delay=_KEY_DELAY)
    except ToolError as exc:
        fresh = _snapshot(phone, stop)
        observed = _field(fresh, label)
        if observed is None or not (_same_name(_text(observed), value) if name else _text(observed) == value):
            raise WebStepBlocked(f"Gõ ô {label} chưa chắc chắn; kiểm tra rồi Tiếp tục") from exc
    if name and state is not None:
        state.name_input_value = value
    if stop.wait(.35):
        raise WebStepBlocked("Đã dừng khi đang chờ ký tự cuối")


def resume_web_index(phone, stop, state, current=None):
    """Use the live page when Continue follows a manual repair."""
    nodes = _visual(phone, stop)
    page = _page(nodes)
    login = state.flow_mode == LOGIN_BY_WEB
    if current is not None and not (_address_bar(nodes) is not None and _amazon_url(nodes) is None):
        # A later address screen is stronger evidence than an old RAM marker.
        stage = None
        saved = any(_visible(n) and _text(n).strip().casefold() == 'address saved' for n in nodes)
        if saved:
            stage = 17
        elif _web_address_target(nodes, 11) is not None:
            stage = 11
        elif _web_address_target(nodes, 12) is not None:
            stage = 12
        elif _web_address_target(nodes, 13) is not None:
            stage = 13
        else:
            labels = {_text(n).strip().casefold() for n in nodes if _visible(n)}
            has_zip = any(re.fullmatch(r'\d{5}(?:-\d{4})?', label) for label in labels)
            default_target = _web_address_target(nodes, 16)
            populated = has_zip and any(label.rstrip(':') == 'city' for label in labels) and any(
                label.rstrip(':') in {'street address', 'address line 1'} for label in labels)
            if has_zip and (default_target is not None or populated):
                stage = 17 if default_target and _web_default_checked(nodes) is True else 16
            elif state.create_address_prefix and (
                    _web_prefix_visible(nodes, state.create_address_prefix) or
                    _web_address_target(nodes, 15, state.create_address_prefix)):
                state.web_address_prefix_sent = True
                stage = 15
            elif _web_address_target(nodes, 14) is not None:
                stage = 14
        if stage is not None:
            offset = 0 if login else 2
            target = stage + offset
            if target < current:
                state.web_address_completed.difference_update(range(stage, 18))
                state.web_address_tap_sent.difference_update(range(stage, 17))
                if stage <= 14:
                    state.web_address_prefix_sent = False
                    state.web_address_suggestion_sent = False
            state.web_create_sent = True
            state.web_post_done = True
            state.web_address_completed.update(range(10, stage))
            if saved:
                state.web_address_completed.add(17)
            return target
    if state.web_create_sent:
        if state.web_post_done:
            offset = 0 if login else 2
            return next((number + offset for number in range(10, 18)
                         if number not in state.web_address_completed), 17 + offset)
        return 9 if login else 11  # Never replay submitted authentication.
    mapping = ({"HOME": 0, "PHONE": 5, "PHONE_FILLED": 6,
                "OTP": 7, "OTP_FILLED": 8} if login else
               {"HOME": 0, "PHONE": 5, "PHONE_FILLED": 6, "NEW": 6,
                "NAME": 7, "NAME_FILLED": 8, "OTP": 9, "OTP_FILLED": 10})
    if page in mapping:
        return mapping[page]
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
    """Browser steps shared by registration and direct-to-OTP web login."""
    login = state.flow_mode == LOGIN_BY_WEB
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
        _account(job, require_name=not login)
        from .account_flow import _national_phone
        value = _national_phone(job)
        nodes = _wait_page(phone, stop, {"PHONE", "PHONE_FILLED", "NEW", "NAME",
                                         "NAME_FILLED", "OTP", "OTP_FILLED"},
                           "ô SĐT", seconds=45)
        if _page(nodes) in {"PHONE", "PHONE_FILLED"}:
            _type_field(phone, nodes, stop, "Enter mobile number or email", value)

    def b5(job, deadline, stop):
        _account(job, require_name=not login)
        if login and state.web_sms_requested_at is not None:
            _wait_page(phone, stop, {"OTP", "OTP_FILLED"},
                       "màn OTP sau Continue đã gửi", seconds=45)
            return
        nodes = _wait_page(phone, stop, {"PHONE", "PHONE_FILLED", "NEW", "NAME",
                                         "NAME_FILLED", "OTP", "OTP_FILLED"},
                           "nút vàng Continue", seconds=30)
        if _page(nodes) in {"PHONE", "PHONE_FILLED"}:
            button = _target(phone, nodes, stop, "Continue")
            if login:
                state.web_sms_requested_at = time.monotonic()
            _tap(phone, button)
            nodes = _wait_page(phone, stop,
                               {"OTP", "OTP_FILLED"} if login else
                               {"NEW", "NAME", "NAME_FILLED", "OTP", "OTP_FILLED"},
                               "màn OTP" if login else "màn tạo tài khoản", seconds=45)
        if login:
            if _page(nodes) not in {"OTP", "OTP_FILLED"}:
                raise WebStepBlocked("Đăng nhập web chưa tới OTP; kiểm tra rồi Tiếp tục")
            return
        if _page(nodes) == "NEW":
            _tap(phone, _target(phone, nodes, stop, "Proceed to create an account"))
            _wait_page(phone, stop, {"NAME", "NAME_FILLED", "OTP", "OTP_FILLED"},
                       "ô nhập tên", seconds=45)

    def b6(job, deadline, stop):
        data = _account(job)
        nodes = _wait_page(phone, stop, {"NAME", "NAME_FILLED", "OTP", "OTP_FILLED"},
                           "ô nhập tên", seconds=40)
        if _page(nodes) in {"NAME", "NAME_FILLED"}:
            _type_field(phone, nodes, stop, "First and last name", data.full_name, state=state)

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
        data = _account(job, require_name=not login)
        nodes = _wait_page(phone, stop, {"OTP", "OTP_FILLED"}, "ô OTP", seconds=45)
        label = _otp_label(nodes)
        field = _field(nodes, label) if label else None
        if field is None:
            nodes = _visual(phone, stop)
            label = _otp_label(nodes)
            field = _field(nodes, label) if label else None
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
            _type_field(phone, fresh, stop, label, state.code)
        on_otp(state.code)
        on_status("Đã nhập mã")

    def b9(job, deadline, stop):
        if state.web_create_sent:
            return
        nodes = _wait_page(phone, stop, {"OTP", "OTP_FILLED"},
                           "nút xác minh OTP" if login else
                           "nút vàng Create your Amazon account", seconds=30)
        # The user's target is the yellow button itself. Do not require a
        # particular next page before completing this instructed step.
        button = (_login_submit_target(phone, nodes, stop, state.code) if login else
                  _target(phone, nodes, stop, "Create your Amazon account"))
        state.web_create_sent = True  # ADB may time out after delivering the tap.
        _tap(phone, button)

    def b9a(job, deadline, stop):
        if state.web_post_done:
            return
        if not state.web_create_sent:
            raise WebStepBlocked("Chưa gửi xác minh OTP ở b9; không chạy b9a")
        while True:
            if state.web_post_duplicate:
                if not state.web_post_back_sent:
                    current = _visual(phone, stop)
                    if not _product_page(current):
                        raise WebStepBlocked("Sản phẩm trùng nhưng màn đã đổi; kiểm tra rồi Tiếp tục")
                    state.web_post_back_sent = True
                    cloud_adb(phone, "shell", "input", "keyevent", "KEYCODE_BACK", timeout=6)
                _wait_visual(phone, stop, _post_storefront,
                             "danh sách Amazon sau Back", seconds=25)
                state.web_post_tap_sent = False
                state.web_post_source_body = ()
                state.web_post_load_until = None
                state.web_post_duplicate = False
                state.web_post_back_sent = False
                state.web_post_retry_scrolls += 1

            if not state.web_post_tap_sent:
                nodes = _wait_visual(phone, stop, _post_storefront,
                                     "trang chủ web Amazon sau xác thực", seconds=40)
                required = 2 + job.index + state.web_post_retry_scrolls
                while state.web_post_scrolls < required or not _product_targets(nodes):
                    if state.web_post_scrolls >= 24:
                        raise WebStepBlocked("Chưa tìm được sản phẩm khác máy trong 24 lượt cuộn")
                    _slow_drag(phone, nodes, stop, on_dispatch=lambda:
                               setattr(state, "web_post_scrolls", state.web_post_scrolls + 1))
                    _browse_wait(stop, time.monotonic() + random.uniform(.7, 1.1))
                    nodes = _wait_visual(phone, stop, _post_storefront,
                                         "danh sách Amazon sau cuộn", seconds=15)
                state.web_post_source_body = _browse_body(nodes)
                target = random.choice(_product_targets(nodes))
                state.web_post_tap_sent = True
                _tap(phone, target)
                state.web_post_load_until = time.monotonic() + random.uniform(2, 3)

            if not state.web_post_product_key:
                def product_ready(nodes):
                    return (_product_page(nodes) and
                            _browse_body(nodes) != state.web_post_source_body)

                if state.web_post_load_until is None:
                    # A timed-out tap may have arrived. Observe it; never tap again.
                    _wait_visual(phone, stop, product_ready,
                                 "trang chi tiết sau cú chạm", seconds=25)
                    state.web_post_load_until = time.monotonic() + random.uniform(2, 3)
                _browse_wait(stop, state.web_post_load_until)
                nodes = _wait_visual(phone, stop, product_ready,
                                     "trang chi tiết sản phẩm", seconds=30)
                key = _post_product_key(nodes)
                if not key:
                    raise WebStepBlocked("Trang sản phẩm chưa có mã ASIN rõ; kiểm tra rồi Tiếp tục")
                if not _reserve_post_product(job, state, key):
                    state.web_post_duplicate = True
                    continue

            nodes = _wait_visual(phone, stop,
                                 lambda n: _post_product_key(n) == state.web_post_product_key,
                                 "sản phẩm đã chọn", seconds=20)
            while state.web_post_product_scrolls < 2:
                _slow_drag(phone, nodes, stop, on_dispatch=lambda:
                           setattr(state, "web_post_product_scrolls",
                                   state.web_post_product_scrolls + 1))
                if state.web_post_product_scrolls == 2:
                    state.web_post_view_until = time.monotonic() + random.uniform(4, 5)
                else:
                    _browse_wait(stop, time.monotonic() + random.uniform(.7, 1.1))
                nodes = _visual(phone, stop)
                if _post_product_key(nodes) != state.web_post_product_key:
                    raise WebStepBlocked("Màn đã đổi khi xem sản phẩm b9a; kiểm tra rồi Tiếp tục")
            if state.web_post_view_until is None:
                state.web_post_view_until = time.monotonic() + random.uniform(4, 5)
            _browse_wait(stop, state.web_post_view_until)
            _wait_visual(phone, stop,
                         lambda n: _post_product_key(n) == state.web_post_product_key,
                         "sản phẩm đã chọn sau khi xem", seconds=8)
            state.web_post_done = True
            return

    def b10(job, deadline, stop):
        if 10 in state.web_address_completed:
            return
        if not state.web_post_done:
            raise WebStepBlocked("Chưa xem xong sản phẩm b9a trên máy này")
        nodes = _web_address_read(phone, stop)
        if _web_address_target(nodes, 11) is not None:
            state.web_address_completed.add(10)
            return
        if 10 in state.web_address_tap_sent:
            _web_address_wait(phone, stop, 11, seconds=25)
            state.web_address_completed.add(10)
            return
        while state.web_address_return_scrolls <= 16:
            nodes = _web_address_read(phone, stop)
            target = _web_address_target(nodes, 10)
            if target is not None:
                state.web_address_tap_sent.add(10)
                _tap(phone, target)
                state.web_address_completed.add(10)
                return
            if not state.web_address_back_sent and \
                    _post_product_for_address(nodes, state):
                state.web_address_back_sent = True
                cloud_adb(phone, "shell", "input", "keyevent", "KEYCODE_BACK", timeout=6)
                if stop.wait(.5):
                    raise WebStepBlocked("Đã dừng sau Back b10")
                continue
            if state.web_address_back_sent and \
                    _post_product_for_address(nodes, state):
                raise WebStepBlocked("b10: Back đã gửi nhưng vẫn ở sản phẩm; kiểm tra rồi Tiếp tục")
            if state.web_address_return_scrolls >= 16:
                break
            _slow_drag(phone, nodes, stop, down=False, on_dispatch=lambda:
                       setattr(state, "web_address_return_scrolls",
                               state.web_address_return_scrolls + 1))
            if stop.wait(.5):
                raise WebStepBlocked("Đã dừng khi tìm thanh giao hàng")
        raise WebStepBlocked("b10: cuộn lên chưa thấy thanh Deliver to … Update")

    def click_address_text(number, next_number):
        def action(job, deadline, stop):
            if number in state.web_address_completed:
                return
            if number - 1 not in state.web_address_completed:
                raise WebStepBlocked(f"Chưa xong b{number-1} trên máy này")
            nodes = _web_address_read(phone, stop)
            if _web_address_target(nodes, next_number) is not None:
                state.web_address_completed.add(number)
                return
            if number in state.web_address_tap_sent:
                _web_address_wait(phone, stop, next_number, seconds=25)
                state.web_address_completed.add(number)
                return
            target = _web_address_target(nodes, number)
            if target is None:
                target = _web_address_wait(phone, stop, number)
            state.web_address_tap_sent.add(number)
            _tap(phone, target)
            state.web_address_completed.add(number)
        return action

    def b14(job, deadline, stop):
        if 14 in state.web_address_completed:
            return
        if 13 not in state.web_address_completed:
            raise WebStepBlocked("Chưa xong b13 trên máy này")
        if state.web_address_prefix_sent:
            state.web_address_completed.add(14)
            return
        target = _web_address_wait(phone, stop, 14)
        _tap(phone, target)  # Tapping the same input again is safe on Continue.
        state.web_address_completed.add(14)

    def b15(job, deadline, stop):
        if 15 in state.web_address_completed:
            return
        if 14 not in state.web_address_completed:
            raise WebStepBlocked("Chưa xong b14 trên máy này")
        nodes = _web_address_read(phone, stop)
        if _web_address_target(nodes, 16) is not None:
            state.web_address_completed.add(15)
            return
        if state.web_address_suggestion_sent:
            _web_address_wait(phone, stop, 16, seconds=25)
            state.web_address_completed.add(15)
            return
        from .create_address_detail_flow import _new_prefix
        if state.create_address_prefix is None:
            state.create_address_prefix = (
                state.create_address_proxy_prefix or _new_prefix())
        if not state.web_address_prefix_sent:
            if (_web_address_target(nodes, 15, state.create_address_prefix) or
                    _web_prefix_visible(nodes, state.create_address_prefix)):
                state.web_address_prefix_sent = True  # User entered it manually.
            else:
                field = _web_address_target(nodes, 14)
                if field is None:
                    field = _web_address_wait(phone, stop, 14)
                _tap(phone, field)
                state.web_address_prefix_sent = True
                try:
                    type_characters(phone, state.create_address_prefix,
                                    AttemptDeadline(90), stop, key_delay=.8)
                except ToolError as exc:
                    raise WebStepBlocked("b15: số đã gửi chưa chắc chắn; kiểm tra rồi Tiếp tục") from exc
                _browse_wait(stop, time.monotonic() + .35)
        target = _web_address_wait(phone, stop, 15,
                                   prefix=state.create_address_prefix, seconds=45)
        state.web_address_suggestion_sent = True
        _tap(phone, target)
        state.web_address_completed.add(15)

    def b16(job, deadline, stop):
        if 16 in state.web_address_completed:
            return
        if 15 not in state.web_address_completed:
            raise WebStepBlocked("Chưa xong b15 trên máy này")
        nodes = _web_address_read(phone, stop)
        checked = _web_default_checked(nodes)
        if checked:
            state.web_address_completed.add(16)
            return
        if 16 in state.web_address_tap_sent:
            if checked is False:
                raise WebStepBlocked("b16: ô mặc định vẫn trống sau cú chạm; sửa rồi Tiếp tục")
            state.web_address_completed.add(16)  # Never toggle twice after uncertain ADB.
            return
        target = _web_address_target(nodes, 16)
        for _ in range(8):
            if target is not None:
                break
            _slow_drag(phone, nodes, stop)
            if stop.wait(.5):
                raise WebStepBlocked('Đã dừng khi tìm địa chỉ mặc định')
            nodes = _web_address_read(phone, stop)
            if _web_default_checked(nodes) is True:
                state.web_address_completed.add(16)
                return
            target = _web_address_target(nodes, 16)
        if target is None:
            raise WebStepBlocked('b16: chưa thấy ô địa chỉ mặc định sau khi cuộn')
        state.web_address_tap_sent.add(16)
        _tap(phone, target)
        state.web_address_completed.add(16)

    def b17(job, deadline, stop):
        if 17 in state.web_address_completed:
            return
        if 16 not in state.web_address_completed:
            raise WebStepBlocked("Chưa xong b16 trên máy này")
        if 17 in state.web_address_tap_sent:
            state.web_address_completed.add(17)  # A submit may have arrived before timeout.
            return
        target = _web_address_wait(phone, stop, 17)
        state.web_address_tap_sent.add(17)
        _tap(phone, target)
        state.web_address_completed.add(17)

    prefix_names = ("b1 mở Browser", "b2 nhập amazon.com",
             "b2a cuộn chậm xem hàng", "b2b xem sản phẩm ngẫu nhiên", "b3 bấm Sign in",
             "b4 nhập SĐT")
    auth_names = (("b5 xác nhận SĐT", "b8 nhập OTP", "b9 xác minh OTP") if login else
                  ("b5 xác nhận SĐT và Proceed", "b6 nhập tên", "b7 xác nhận tên",
                   "b8 nhập OTP", "b9 bấm nút vàng tạo tài khoản"))
    tail_names = ("b9a cuộn và xem sản phẩm khác máy", "b10 mở vị trí giao hàng",
             "b11 Manage address book", "b12 Add a new address",
             "b13 Enter an address manually", "b14 chạm ô Street address",
             "b15 chọn gợi ý địa chỉ", "b16 chọn địa chỉ mặc định",
             "b17 Add address")
    names = prefix_names + auth_names + tail_names
    actions = (b1, b2, b2a, b2b, b3, b4) + ((b5, b8, b9) if login else
               (b5, b6, b7, b8, b9)) + (b9a,
               b10, click_address_text(11, 12), click_address_text(12, 13),
               click_address_text(13, 14), b14, b15, b16, b17)
    return tuple(PostMenuStep(name, guarded(action)) for name, action in zip(names, actions))
