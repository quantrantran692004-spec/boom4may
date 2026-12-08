"""Shared app 2FA setup, one phone and one resumable state at a time."""
from __future__ import annotations

import base64
import binascii
import io
import math
import re
import time
from urllib.parse import parse_qs, urlsplit

from .account_flow import (_bounds, _clear_name_input, _keyboard_visible, _read_hierarchy as _account_read_hierarchy, _tap,
                           _tap_for_transition, _text, _visible)
from .cloud import cloud_adb, cloud_screenshot
from .core import ToolError
from .create_address_detail_flow import _scroll
from .marketplace_flow import (_account_tab, _foreground, _read as _marketplace_read, _read_text_region,
                               _search_active, _size)
from .otp import wait_for_new_otp
from .post_menu import AttemptDeadline, PostMenuStep, type_characters
from .two_fa import TwoFASetupPending, totp_code


def _norm(value):
    return re.sub(r'[^a-z0-9]+', '', value.casefold())


def _find(nodes, label):
    wanted = _norm(label)
    found = {n['bounds']: n for n in nodes if _visible(n) and _norm(_text(n)) == wanted}
    return next(iter(found.values())) if len(found) == 1 else None


def _same_target_position(first, second):
    ax1, ay1, ax2, ay2 = _bounds(first)
    bx1, by1, bx2, by2 = _bounds(second)
    height = min(ay2 - ay1, by2 - by1)
    return (abs((ay1 + ay2) - (by1 + by2)) / 2 <= max(3, height * .2) and
            min(ax2, bx2) - max(ax1, bx1) >= min(ax2 - ax1, bx2 - bx1) * .75)


def _morelogin_reader(phone):
    from .isolated_reader import current
    reader = current(phone.serial)
    owner = getattr(reader, 'relay_owner_pid', None)
    return reader if isinstance(owner, int) and owner > 0 else None


def _read(phone, deadline, stop, *, visual=False, navigation=False):
    reader = _morelogin_reader(phone)
    if reader is not None and (visual or navigation):
        return reader.call('visual' if visual else 'navigation',
                           min(45 if visual else 35, deadline.remaining()), stop)
    return _marketplace_read(phone, deadline, stop, visual=visual, navigation=navigation)


def _read_hierarchy(phone, deadline, stop):
    reader = _morelogin_reader(phone)
    if reader is not None:
        return reader.call('hierarchy', min(35, deadline.remaining()), stop)
    return _account_read_hierarchy(phone, deadline, stop)


def _read_text(phone, deadline, stop):
    reader = _morelogin_reader(phone)
    if reader is not None:
        return reader.call('visual_text', min(45, deadline.remaining()), stop, crop=(.02, .98))
    return _read_text_region(phone, deadline, stop, (.02, .98))


def _read_with_fallback(phone, deadline, stop):
    for attempt in range(3):
        read_succeeded = False
        try:
            nodes = _read_text(phone, deadline, stop)
            read_succeeded = True
            if nodes:
                return nodes
        except ToolError:
            if stop.is_set():
                raise
        try:
            nodes = _read(phone, deadline, stop, navigation=True)
            read_succeeded = True
            if nodes:
                return nodes
        except ToolError:
            if stop.is_set():
                raise
        if read_succeeded:
            return []
        if attempt < 2 and stop.wait(.5):
            raise ToolError('Đã dừng máy này')
    raise ToolError('Chưa đọc được màn 2FA sau ba lần; kiểm tra máy này')


def _scroll_to_top(phone, deadline):
    """Move toward the top when the Account header is out of view."""
    _foreground(phone, deadline)
    width, height = _size(phone, deadline)
    cloud_adb(phone, 'shell', 'input', 'swipe', str(width // 2), str(int(height * .30)),
              str(width // 2), str(int(height * .82)), '700', timeout=6)


def _scroll_to_authenticator(phone, deadline):
    """Move down a page promptly while searching for the app option."""
    _foreground(phone, deadline)
    width, height = _size(phone, deadline)
    cloud_adb(phone, 'shell', 'input', 'swipe', str(width // 2), str(int(height * .80)),
              str(width // 2), str(int(height * .30)), '550', timeout=6)


def _wait_target(phone, label, deadline, stop, *, scroll=False, return_to_top=False,
                 fast_scroll=False):
    """Find just the action asked for; layouts and other text may change."""
    for attempt in range(18):
        if stop.is_set():
            raise ToolError('Đã dừng máy này')
        nodes = _read_with_fallback(phone, deadline, stop)
        found = _find(nodes, label)
        if found is not None:
            return nodes, found
        if attempt in ({5, 10} if fast_scroll else {0, 5, 10}):
            try:
                native = _read(phone, deadline, stop, navigation=True)
                found = _find(native, label)
                if found is not None:
                    return native, found
            except ToolError:
                if stop.is_set():
                    raise
        old_page = fast_scroll and _find(nodes, 'Get Started') is not None
        if nodes and scroll and not old_page and (0 if fast_scroll else 2) <= attempt < 14:
            if fast_scroll:
                _scroll_to_authenticator(phone, deadline)
            else:
                _scroll(phone, deadline)
        elif nodes and return_to_top and attempt in {2, 5, 8, 11}:
            _scroll_to_top(phone, deadline)
        if stop.wait(.2 if fast_scroll or not (scroll or return_to_top) else .5):
            raise ToolError('Đã dừng máy này')
    raise ToolError(f'Chưa tìm thấy {label}; giữ nguyên máy để kiểm tra')


def _orders_page(nodes):
    """These labels identify the orders page, not a required 2FA layout."""
    return any(_find(nodes, label) is not None for label in
               ('Purchase history', 'Search all orders'))


def _wait_login_security(phone, state, deadline, stop):
    """If Account opened Orders, return to the person tab and select Account."""
    for attempt in range(18):
        if stop.is_set():
            raise ToolError('Đã dừng máy này')
        nodes = _read_with_fallback(phone, deadline, stop)
        target = _find(nodes, 'Login & security')
        if target is not None:
            state.two_fa_orders_recovery = ''
            return nodes, target
        orders = _orders_page(nodes)
        if orders and not state.two_fa_orders_recovery:
            navigation = _read(phone, deadline, stop, navigation=True)
            person = _account_tab(phone, navigation, deadline)
            if stop.is_set():
                raise ToolError('Đã dừng máy này')
            _foreground(phone, deadline)
            state.two_fa_orders_recovery = 'person_sent'
            _tap_for_transition(phone, person, deadline)
        if state.two_fa_orders_recovery == 'person_sent':
            _, account = _wait_target(phone, 'Account', deadline, stop,
                                      return_to_top=True)
            if stop.is_set():
                raise ToolError('Đã dừng máy này')
            _foreground(phone, deadline)
            state.two_fa_orders_recovery = 'account_sent'
            _tap_for_transition(phone, account, deadline)
        elif nodes and not orders and attempt >= 2:
            _scroll(phone, deadline)
        if stop.wait(.5):
            raise ToolError('Đã dừng máy này')
    raise ToolError('Chưa tìm thấy Login & security; giữ nguyên máy để kiểm tra')


def _stable_login_security_target(phone, state, deadline, stop):
    for _ in range(5):
        _, first = _wait_login_security(phone, state, deadline, stop)
        if stop.wait(.4):
            raise ToolError('Đã dừng máy này')
        _foreground(phone, deadline)
        _, fresh = _wait_login_security(phone, state, deadline, stop)
        if _same_target_position(first, fresh):
            return fresh
    raise ToolError('Hàng Login & security còn di chuyển; giữ bước để đọc lại')


def _password_action(nodes):
    labels = [n for n in nodes if _visible(n) and _norm(_text(n)) == 'password']
    if len(labels) != 1:
        return None
    _, top, _, bottom = _bounds(labels[0])
    candidates = [n for n in nodes if _visible(n) and _norm(_text(n)) in {'create', 'edit'}
                  and abs((_bounds(n)[1] + _bounds(n)[3]) / 2 - (top + bottom) / 2)
                  <= max(55, (bottom - top) * 3)]
    if len(candidates) != 1:
        return None
    return candidates[0]


def _key_from_nodes(nodes):
    """Read contiguous Base32 lines; never include a key in an error message."""
    lines = []
    for node in nodes:
        if not _visible(node):
            continue
        value = node.get('text', '').strip()
        if not re.fullmatch(r'[A-Z2-7]+(?:[\s-]+[A-Z2-7]+)*', value):
            continue
        compact = re.sub(r'[\s-]+', '', value)
        if len(compact) < 4:
            continue
        lines.append((_bounds(node), compact))
    lines.sort(key=lambda item: (item[0][1], item[0][0]))
    clusters = []
    for box, value in lines:
        if clusters:
            previous = clusters[-1][-1][0]
            height = max(previous[3] - previous[1], box[3] - box[1])
            if (-height * .25 <= box[1] - previous[3] <= height * 1.2 and
                    abs(box[0] - previous[0]) <= height * 2):
                clusters[-1].append((box, value))
                continue
        clusters.append([(box, value)])
    candidates = set()
    for cluster in clusters:
        secret = ''.join(value for _, value in cluster)
        if len(secret) < 16:
            continue
        try:
            base64.b32decode(secret + '=' * (-len(secret) % 8))
        except (binascii.Error, ValueError):
            continue
        candidates.add(secret)
    if len(candidates) != 1:
        raise ToolError('Chưa đọc rõ duy nhất khóa 2FA; giữ nguyên màn để kiểm tra')
    return next(iter(candidates))


def _otp_uri_secret(value):
    """Accept only standard six-digit TOTP QR data, without logging its contents."""
    parsed = urlsplit(value)
    if parsed.scheme.casefold() != 'otpauth' or parsed.netloc.casefold() != 'totp':
        return ''
    params = parse_qs(parsed.query)
    if (len(params.get('secret', [])) != 1 or
            any(len(params.get(key, [])) > 1 for key in ('algorithm', 'digits', 'period')) or
            params.get('algorithm', ['SHA1'])[0].upper() != 'SHA1' or
            params.get('digits', ['6'])[0] != '6' or params.get('period', ['30'])[0] != '30'):
        return ''
    secret = re.sub(r'\s+', '', params['secret'][0]).upper().rstrip('=')
    if not re.fullmatch(r'[A-Z2-7]{16,}', secret):
        return ''
    try:
        base64.b32decode(secret + '=' * (-len(secret) % 8))
    except (binascii.Error, ValueError):
        return ''
    return secret


def _qr_key_from_image(data, stop):
    """Optional QR fallback, with pixels and result kept in memory only."""
    try:
        import cv2
        import numpy as np
        image = cv2.imdecode(np.frombuffer(data, dtype=np.uint8), cv2.IMREAD_COLOR)
        if image is None:
            return ''
        detector = cv2.QRCodeDetector()
        for scale in (1, 2, 3):
            if stop.is_set():
                return ''
            frame = (image if scale == 1 else
                     cv2.resize(image, None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC))
            value, _points, _ = detector.detectAndDecode(frame)
            secret = _otp_uri_secret(value)
            if secret:
                return secret
    except Exception:
        return ''  # QR is an optional fallback; text reading remains available.
    return ''


def _edit_field(phone, deadline, stop, kind):
    """Find the current password/OTP field from native controls or OCR."""
    try:
        native = _read_hierarchy(phone, deadline, stop)
    except ToolError:
        if stop.is_set():
            raise
        native = []
    fields = [n for n in native if _visible(n) and n.get('class') == 'android.widget.EditText'
              and 'search' not in _text(n) and 'search' not in n.get('resource-id', '').casefold()]
    if len(fields) == 1:
        return fields[0]
    try:
        visual = _read(phone, deadline, stop, visual=True)
    except ToolError:
        if stop.is_set():
            raise
        visual = []
    fields = [n for n in visual if _visible(n) and n.get('class') == 'android.widget.EditText'
              and n.get('vision-field-kind') == kind]
    if len(fields) == 1:
        return fields[0]
    # Some WebViews expose the placeholder inside, rather than above, the box.
    # Locate its real border in this phone's current screenshot, not by image matching.
    from PIL import Image
    from .vision import _field_is_blank, _input_box, _single_input_border, ocr_nodes
    screenshot = cloud_screenshot(phone, timeout=6)
    image = Image.open(io.BytesIO(screenshot)).convert('RGB')
    nodes = ocr_nodes(screenshot, stop=stop, remaining=deadline.remaining, text_only=True)
    if kind == 'security_sms':
        heading = _find(nodes, 'Enter verification code')
        button = _find(nodes, 'Submit code')
        if heading is None or button is None:
            raise ToolError('Chưa tìm thấy ô xác minh SMS của máy này')
        left, _, right, start = _bounds(heading)
        end = _bounds(button)[1]
        candidates = set()
        for anchor_y in range(start, max(start, end - 10), 4):
            synthetic = (left, anchor_y - 1, right, anchor_y)
            box = _input_box(image, synthetic, 0,
                             [{'text': 'Enter security code', 'box': synthetic}])
            if box and box[1] >= start and box[3] <= end:
                candidates.add(box)
        box = _single_input_border(candidates)
        if box is None or not _field_is_blank(image, box):
            raise ToolError('Chưa xác nhận được ô SMS trống; kiểm tra máy này')
        x1, y1, x2, y2 = box
        return {'class': 'android.widget.EditText', 'vision': 'true', 'text': '',
                'bounds': f'[{x1},{y1}][{x2},{y2}]'}
    anchors = [n for n in nodes if _visible(n) and
               ((_norm(_text(n)) == 'enterotp') if kind == 'otp' else
                _norm(_text(n)).startswith('passwordatleast'))]
    if len(anchors) != 1:
        raise ToolError('Chưa tìm được ô nhập duy nhất; giữ nguyên máy để kiểm tra')
    left, top, right, bottom = _bounds(anchors[0])
    if kind == 'otp':
        # The visible placeholder itself lies inside the input and is tappable.
        return {'class': 'android.widget.EditText', 'vision': 'true', 'text': '',
                'bounds': anchors[0]['bounds']}
    height = bottom - top
    candidates = set()
    shifts = (0,)
    for shift in shifts:
        anchor_y = bottom - shift
        synthetic = (left, anchor_y - 1, right, anchor_y)
        detections = [{'text': 'Enter security code' if kind == 'otp' else 'Password',
                       'box': synthetic}]
        box = _input_box(image, synthetic, 0, detections)
        if box and (kind != 'otp' or
                    (box[0] < left < right < box[2] and box[1] < top < bottom < box[3])):
            candidates.add(box)
    box = _single_input_border(candidates)
    if box is None:
        raise ToolError('Chưa tìm được viền ô nhập; giữ nguyên máy để kiểm tra')
    if not _field_is_blank(image, box):
        raise ToolError('Ô mật khẩu có nội dung chưa xác nhận; kiểm tra máy trước khi gõ')
    x1, y1, x2, y2 = box
    return {'class': 'android.widget.EditText', 'vision': 'true', 'text': '',
            'bounds': f'[{x1},{y1}][{x2},{y2}]'}


def _type_totp_digits(phone, value, deadline, stop):
    """Send six individual Android key events in one ADB shell session."""
    if not re.fullmatch(r'[0-9]{6}', value):
        raise ToolError('Mã 2FA phải có đúng sáu chữ số')
    if stop.is_set():
        raise ToolError('Đã dừng khi đang nhập mã 2FA')
    commands = ''.join(f'input text {digit} || exit 1\n' for digit in value)
    result = cloud_adb(phone, 'shell', input_text=commands, check=False,
                       timeout=max(1, math.ceil(min(deadline.remaining(), 10))))
    if result.returncode:
        raise ToolError('Chưa xác nhận nhập xong mã 2FA; kiểm tra ô trên máy')


def _type_once(phone, deadline, stop, state, kind, value):
    sent_name, done_name = {
        'password': ('two_fa_password_sent', 'two_fa_password_input_done'),
        'otp': ('two_fa_otp_sent', 'two_fa_otp_input_done'),
        'security_sms': ('two_fa_security_sms_sent', 'two_fa_security_sms_input_done'),
    }[kind]
    if getattr(state, done_name):
        return
    if getattr(state, sent_name):
        field = _edit_field(phone, deadline, stop, kind)
        if field.get('vision') != 'true' and field.get('text', '') == value:
            setattr(state, done_name, True)
            return
        raise ToolError('Lần nhập trước chưa xác nhận xong; kiểm tra ô trên máy trước khi tiếp tục')
    field = _edit_field(phone, deadline, stop, kind)
    current = field.get('text', '').strip()
    if current and current == value:
        setattr(state, done_name, True)
        return
    if current and _norm(current) not in {'enterotp', 'password'}:
        raise ToolError('Ô nhập đã có nội dung; kiểm tra máy trước khi tiếp tục')
    _foreground(phone, deadline)
    _tap_for_transition(phone, field, deadline)
    if field.get('vision') == 'true':
        if stop.wait(.2) or not _keyboard_visible(phone, deadline):
            raise ToolError('Ô nhập chưa nhận bàn phím; kiểm tra máy trước khi gõ')
    else:
        refreshed = _edit_field(phone, deadline, stop, kind)
        if refreshed.get('focused') != 'true' and not _keyboard_visible(phone, deadline):
            raise ToolError('Ô nhập chưa nhận bàn phím; kiểm tra máy trước khi gõ')
    setattr(state, sent_name, True)
    if kind == 'otp':
        _type_totp_digits(phone, value, deadline, stop)
    else:
        type_characters(phone, value, deadline, stop)
    setattr(state, done_name, True)


def _dismiss_keyboard(phone, deadline, stop):
    if _keyboard_visible(phone, deadline):
        cloud_adb(phone, 'shell', 'input', 'keyevent', 'KEYCODE_BACK', timeout=6)
        if stop.wait(.3):
            raise ToolError('Đã dừng máy này')


def _clear_expired_totp(phone, state, deadline, stop):
    """Only replace an expired TOTP when native readback proves its value."""
    if state.two_fa_otp_period is None:
        raise ToolError('Không xác định được mã 2FA cũ; kiểm tra ô mã trên máy')
    old_code = totp_code(state.two_fa_secret, timestamp=state.two_fa_otp_period * 30)
    field = _edit_field(phone, deadline, stop, 'otp')
    if field.get('vision') == 'true' or field.get('text', '') != old_code:
        raise ToolError('Mã 2FA đã hết hạn; chưa xác nhận được ô mã để thay tự động')
    _foreground(phone, deadline)
    _tap_for_transition(phone, field, deadline)
    focused = _edit_field(phone, deadline, stop, 'otp')
    if focused.get('vision') == 'true' or focused.get('focused') != 'true' or focused.get('text', '') != old_code:
        raise ToolError('Chưa xác nhận được ô mã cũ đang được chọn')
    _clear_name_input(phone, deadline)
    cleared = _edit_field(phone, deadline, stop, 'otp')
    if cleared.get('text', '') not in {'', 'Enter OTP'}:
        raise ToolError('Chưa xác nhận ô mã đã trống sau khi xóa')
    state.two_fa_otp_sent = False
    state.two_fa_otp_input_done = False
    state.two_fa_otp_period = None


def _security_sms_screen(nodes):
    return (_find(nodes, 'Enter verification code') is not None and
            _find(nodes, 'Submit code') is not None)


def _expanded_key_screen(nodes):
    """The opened help shows a heading and link with the same text plus a key."""
    matches = {n['bounds'] for n in nodes if _visible(n) and
               _norm(_text(n)) == 'howtoaddatextcode'}
    if len(matches) < 2:
        return False
    try:
        _key_from_nodes(nodes)
    except ToolError:
        return False
    return True


def _next_setup_screen_visible(number, nodes):
    """Only reconcile uncertain taps using the next instructed target."""
    labels = {1: 'Account', 2: 'Login & security', 4: 'Set a password', 5: 'Save password',
              6: '2-step verification', 7: 'Get Started',
              8: 'Use an authenticator app', 9: 'How to add a text code?',
              11: "Don't require OTP on this browser"}
    if number == 3:
        return _security_sms_screen(nodes) or _password_action(nodes) is not None
    if number == 10:
        return _expanded_key_screen(nodes)
    return number in labels and _find(nodes, labels[number]) is not None


def _browsing_history(nodes):
    return _find(nodes, 'Your Browsing History') is not None


def _security_overview(nodes):
    """Recognize the security page itself, not its link on the Account page."""
    labels = {_norm(_text(node)) for node in nodes if _visible(node)}
    return ('loginsecurity' in labels and
            bool(labels & {'passkey', 'primarymobilenumber', 'email'}))


def _wait_security_destination(phone, state, deadline, stop):
    """Confirm Password/SMS, recovering once from the observed wrong page."""
    saw_security_page = False
    for attempt in range(18):
        if stop.is_set():
            raise ToolError('Đã dừng máy này')
        nodes = _read_with_fallback(phone, deadline, stop)
        if _security_sms_screen(nodes) or _password_action(nodes) is not None:
            state.two_fa_history_recovery = ''
            return
        if _browsing_history(nodes):
            if not state.two_fa_history_recovery:
                _foreground(phone, deadline)
                state.two_fa_history_recovery = 'back_sent'
                try:
                    cloud_adb(phone, 'shell', 'input', 'keyevent', 'KEYCODE_BACK', timeout=6)
                except ToolError:
                    deadline.recovering('Lệnh Back chưa xác nhận · đang đọc lại màn')
            elif state.two_fa_history_recovery == 'security_sent':
                raise ToolError('Vẫn vào Browsing History sau khi chọn lại; kiểm tra máy này')
        elif state.two_fa_history_recovery == 'back_sent':
            target = _stable_login_security_target(phone, state, deadline, stop)
            state.two_fa_history_recovery = 'security_sent'
            try:
                _tap(phone, target, deadline)
            except ToolError:
                deadline.recovering('Cú chọn Login & security chưa xác nhận · đang đọc lại màn')
        else:
            if _find(nodes, 'Login & security') is not None:
                saw_security_page = True
            if _security_overview(nodes) or (saw_security_page and attempt >= 2):
                _scroll(phone, deadline)
        if stop.wait(.5):
            raise ToolError('Đã dừng máy này')
    raise ToolError('Chưa xác nhận được Password hoặc màn SMS sau Login & security')


def _passkey_page(nodes):
    return (_find(nodes, 'Passkey') is not None and
            _find(nodes, 'Privacy considerations') is not None)


def _wait_password_destination(phone, state, deadline, stop):
    """Confirm Set a password and recover once from the observed Passkey page."""
    for _ in range(18):
        if stop.is_set():
            raise ToolError('Đã dừng máy này')
        nodes = _read_with_fallback(phone, deadline, stop)
        if _find(nodes, 'Set a password') is not None:
            state.two_fa_passkey_recovery = ''
            return
        if _passkey_page(nodes):
            if not state.two_fa_passkey_recovery:
                _foreground(phone, deadline)
                state.two_fa_passkey_recovery = 'back_sent'
                try:
                    cloud_adb(phone, 'shell', 'input', 'keyevent', 'KEYCODE_BACK', timeout=6)
                except ToolError:
                    deadline.recovering('Lệnh Back từ Passkey chưa xác nhận · đang đọc lại màn')
            elif state.two_fa_passkey_recovery == 'password_sent':
                raise ToolError('Vẫn vào Passkey sau khi chọn lại Password; kiểm tra máy này')
        elif state.two_fa_passkey_recovery == 'back_sent':
            target = _password_action(nodes)
            if target is not None and _norm(_text(target)) == 'create':
                if stop.wait(.4):
                    raise ToolError('Đã dừng máy này')
                _foreground(phone, deadline)
                fresh = _password_action(_read_with_fallback(phone, deadline, stop))
                if (fresh is None or _norm(_text(fresh)) != 'create' or
                        not _same_target_position(target, fresh)):
                    continue
                state.two_fa_passkey_recovery = 'password_sent'
                try:
                    _tap(phone, fresh, deadline)
                except ToolError:
                    deadline.recovering('Cú chọn Password chưa xác nhận · đang đọc lại màn')
        if stop.wait(.5):
            raise ToolError('Đã dừng máy này')
    raise ToolError('Chưa xác nhận được Set a password sau khi chọn Password')


def _handle_security_sms(phone, state, job, deadline, stop):
    """Use this machine's new SMS once when Login & security requests it."""
    if state.two_fa_security_sms_submit_sent:
        return  # Wait for the form to disappear; never send Submit twice.
    if not state.two_fa_security_sms_code:
        if state.two_fa_security_sms_requested_at is None:
            state.two_fa_security_sms_requested_at = time.monotonic()
        previous = state.code or job.account.browser_otp or None
        while True:
            try:
                state.two_fa_security_sms_code = wait_for_new_otp(
                    job.account.otp_url, previous, timeout=min(30, deadline.remaining()),
                    stop=stop, not_before=state.two_fa_security_sms_requested_at + 4)
                break
            except ToolError as exc:
                if stop.is_set() or 'Hết thời gian chờ lượt đọc OTP' not in str(exc):
                    raise
                deadline.recovering('Đang chờ mã SMS xác minh mới của máy này')
    _type_once(phone, deadline, stop, state, 'security_sms', state.two_fa_security_sms_code)
    _dismiss_keyboard(phone, deadline, stop)
    _, button = _wait_target(phone, 'Submit code', deadline, stop)
    _foreground(phone, deadline)
    state.two_fa_security_sms_submit_sent = True
    try:
        _tap(phone, button, deadline)
    except ToolError as exc:
        raise ToolError('Đã gửi Submit code nhưng chưa xác nhận được; kiểm tra máy này') from exc


def _checkbox(phone, nodes, deadline, stop):
    """Read the live checkbox, falling back to the small region next to its label."""
    label = _find(nodes, "Don't require OTP on this browser")
    if label is None:
        raise ToolError('Chưa tìm thấy ô lựa chọn OTP trên máy này')
    try:
        native = _read_hierarchy(phone, deadline, stop)
    except ToolError:
        native = []
    checkboxes = [n for n in native if _visible(n) and
                  (n.get('class', '').endswith('CheckBox') or n.get('checkable') == 'true')]
    native_box = checkboxes[0] if len(checkboxes) == 1 else None
    if native_box is not None and native_box.get('checked') == 'true':
        return native_box, True
    from PIL import Image
    try:
        img = Image.open(io.BytesIO(cloud_screenshot(phone, timeout=6))).convert('RGB')
    except (ToolError, OSError):
        if native_box is not None and native_box.get('checked') == 'false':
            return native_box, False
        raise ToolError('Chưa đọc được ô lựa chọn OTP của máy này') from None
    x1, y1, _, y2 = _bounds(label)
    h = max(10, y2 - y1)
    x, y = max(2, int(x1 - h * 1.2)), (y1 + y2) // 2
    radius = max(3, int(h * .3))
    crop = img.crop((max(0, x-radius), max(0, y-radius),
                     min(img.width, x+radius+1), min(img.height, y+radius+1)))
    pixels = list(crop.getdata())
    marked = sum(1 for r, g, b in pixels if max(r, g, b) < 130 or
                 (b > r + 20 and b > 90))
    target = native_box or {'bounds': f'[{x-1},{y-1}][{x+1},{y+1}]'}
    return target, marked > len(pixels) * .12


def _browse_tab(phone, nodes, deadline):
    """Locate Browse on this phone; use its own dimensions if its label is absent."""
    matches = {n['bounds']: n for n in nodes if _visible(n) and (
        (n.get('content-desc') or _text(n)).casefold().startswith('browse menu tab') or
        n.get('resource-id', '').rsplit('/', 1)[-1].casefold() in {
            'browse_tab', 'menu_tab', 'tab_browse', 'bottom_nav_browse'})}
    if len(matches) == 1:
        return next(iter(matches.values()))
    if len(matches) > 1:
        raise ToolError('Không xác định được tab ba gạch duy nhất trên máy này')
    width, height = _size(phone, deadline)
    x, y = round(width * .86), round(height * .93)
    return {'bounds': f'[{x-1},{y-1}][{x+1},{y+1}]'}


def _navigation_nodes(phone, deadline, stop):
    for attempt in range(3):
        if stop.is_set():
            raise ToolError('Đã dừng máy này')
        try:
            nodes = _read(phone, deadline, stop, navigation=True)
        except ToolError:
            if stop.is_set():
                raise
            nodes = []
        if nodes and not _search_active(nodes):
            return nodes
        if attempt < 2 and stop.wait(.4):
            raise ToolError('Đã dừng máy này')
    raise ToolError('Chưa thấy thanh điều hướng Amazon; giữ nguyên máy để kiểm tra')


def build_steps(phone, state):
    """One sequence for Create and Login, with independent per-phone markers."""
    names = ('mở hình người', 'mở Account', 'mở Login & security',
             'tìm Password', 'mở Set a password', 'lưu mật khẩu',
             'bật 2-step verification', 'Get Started', 'chọn authenticator app',
             'mở mã chữ', 'nhập và xác nhận mã', 'tích lựa chọn OTP',
             'hoàn tất bật 2FA', 'mở hình người sau 2FA',
             'mở ba gạch sau 2FA', 'mở Shop by Department', 'mở Books',
             'mở See all deals', 'chờ hướng dẫn chọn sách')

    def run(number, job, outer, stop):
        if state.two_fa_setup_skip is None:
            state.two_fa_setup_skip = bool(state.flow_mode == 'login' and job.account and
                                           job.account.two_fa.strip())
        if state.two_fa_setup_skip or number in state.two_fa_setup_done:
            return
        if job.account is None:
            raise ToolError('Thiếu thông tin Amazon của máy này')
        deadline = AttemptDeadline(min(180, outer.remaining()), notice=outer.notice)
        if number == 19:
            raise TwoFASetupPending('Đã bấm See all deals; chờ hướng dẫn chọn sách')
        if (not state.morelogin_country_fallback and number == 3 and
                number in state.two_fa_setup_sent):
            _wait_security_destination(phone, state, deadline, stop)
            state.two_fa_setup_done.add(number)
            return
        if (not state.morelogin_country_fallback and number == 4 and
                number in state.two_fa_setup_sent):
            _wait_password_destination(phone, state, deadline, stop)
            state.two_fa_setup_done.add(number)
            return
        if not state.morelogin_country_fallback and number == 5 and not state.two_fa_existing_password:
            nodes = _read_with_fallback(phone, deadline, stop)
            if _find(nodes, 'Save password') is not None:
                state.two_fa_setup_done.add(number)
                return
            if _passkey_page(nodes) or state.two_fa_passkey_recovery:
                _wait_password_destination(phone, state, deadline, stop)
        if (state.morelogin_country_fallback and number <= 11 and
                number in state.two_fa_setup_sent):
            nodes = _read_with_fallback(phone, deadline, stop)
            if _next_setup_screen_visible(number, nodes):
                state.two_fa_setup_done.add(number)
                return
            if number == 3 and _security_overview(nodes):
                _wait_security_destination(phone, state, deadline, stop)
                state.two_fa_setup_done.add(number)
                return
            raise ToolError('Thao tác trước chưa xác nhận; kiểm tra màn rồi Tiếp tục')
        if state.morelogin_country_fallback and number == 10:
            nodes = _read_with_fallback(phone, deadline, stop)
            if _expanded_key_screen(nodes):
                state.two_fa_setup_done.add(number)
                return
        if number in {1, 14, 15}:
            nodes = (_read(phone, deadline, stop, navigation=True) if number == 1 else
                     _navigation_nodes(phone, deadline, stop))
            target = (_browse_tab(phone, nodes, deadline) if number == 15 else
                      _account_tab(phone, nodes, deadline))
            if number == 15 and target.get('selected') == 'true':
                state.two_fa_setup_done.add(number)
                return
        elif number == 3:
            if state.morelogin_country_fallback:
                _, target = _wait_login_security(phone, state, deadline, stop)
            else:
                target = _stable_login_security_target(phone, state, deadline, stop)
        elif number in {2, 5, 7, 8, 9, 10, 13, 16, 17, 18}:
            if number == 5 and state.two_fa_existing_password:
                state.two_fa_setup_done.add(number)
                return
            labels = {2: 'Account', 3: 'Login & security', 5: 'Set a password',
                      7: 'Turn on', 8: 'Get Started', 9: 'Use an authenticator app',
                      10: 'How to add a text code?',
                      13: 'Got it. Turn on Two-Step Verification',
                      16: 'Shop by Department', 17: 'Books', 18: 'See all deals'}
            if number == 9:
                _, target = _wait_target(phone, labels[number], deadline, stop,
                                         scroll=True, fast_scroll=True)
            else:
                nodes, target = _wait_target(phone, labels[number], deadline, stop,
                                         scroll=number in {7, 10, 17, 18},
                                         return_to_top=number == 2)
                if number == 16 and _find(nodes, 'Books') is not None:
                    state.two_fa_setup_done.add(number)
                    return  # The department list is already expanded.
            if number == 2:
                # The Account row may move while a page settles; tap fresh bounds.
                _, target = _wait_target(phone, labels[number], deadline, stop,
                                         return_to_top=True)
            elif number == 10 and not state.two_fa_qr_secret:
                try:
                    _foreground(phone, deadline)
                    state.two_fa_qr_secret = _qr_key_from_image(
                        cloud_screenshot(phone, timeout=6), stop)
                except ToolError:
                    if stop.is_set():
                        raise
        elif number == 4:
            target = None
            for attempt in range(16):
                nodes = _read_with_fallback(phone, deadline, stop)
                if (not state.morelogin_country_fallback and
                        (_browsing_history(nodes) or state.two_fa_history_recovery)):
                    _wait_security_destination(phone, state, deadline, stop)
                    continue
                if not state.morelogin_country_fallback:
                    if _find(nodes, 'Set a password') is not None:
                        state.two_fa_setup_done.add(number)
                        return
                    if _passkey_page(nodes) or state.two_fa_passkey_recovery:
                        _wait_password_destination(phone, state, deadline, stop)
                        state.two_fa_setup_done.add(number)
                        return
                if _security_sms_screen(nodes):
                    _handle_security_sms(phone, state, job, deadline, stop)
                    if stop.wait(.5):
                        raise ToolError('Đã dừng máy này')
                    continue
                target = _password_action(nodes)
                if target is not None:
                    if not state.morelogin_country_fallback and _norm(_text(target)) == 'create':
                        if stop.wait(.4):
                            raise ToolError('Đã dừng máy này')
                        _foreground(phone, deadline)
                        fresh = _password_action(_read_with_fallback(phone, deadline, stop))
                        if (fresh is None or _norm(_text(fresh)) != 'create' or
                                not _same_target_position(target, fresh)):
                            target = None
                            continue
                        target = fresh
                    break
                if _security_overview(nodes) or (nodes and attempt >= 2):
                    _scroll(phone, deadline)
                if stop.wait(.5):
                    raise ToolError('Đã dừng máy này')
            if target is None:
                if state.two_fa_security_sms_submit_sent:
                    raise ToolError('Đã bấm Submit code nhưng chưa tới Password; kiểm tra máy này')
                raise ToolError('Chưa tìm được nút Password; giữ nguyên máy để kiểm tra')
            if _norm(_text(target)) == 'edit':
                state.two_fa_existing_password = True
                state.two_fa_setup_done.add(number)
                return
        elif number == 6:
            if state.two_fa_existing_password:
                state.two_fa_setup_done.add(number)
                return
            _type_once(phone, deadline, stop, state, 'password', job.account.password)
            _dismiss_keyboard(phone, deadline, stop)
            _, target = _wait_target(phone, 'Save password', deadline, stop)
        elif number == 11:
            if state.two_fa_otp_sent:
                observed = _read_text(phone, deadline, stop)
                if _find(observed, "Don't require OTP on this browser") is not None:
                    state.two_fa_setup_done.add(number)
                    return  # The user completed the prior verification manually.
            if not state.two_fa_secret:
                previous = None
                for _ in range(10):
                    try:
                        current = _key_from_nodes(_read_text(phone, deadline, stop))
                    except ToolError:
                        if stop.is_set():
                            raise
                        current = None
                    if current and current == state.two_fa_qr_secret:
                        state.two_fa_secret = current
                        break
                    if current and current == previous:
                        if state.two_fa_qr_secret and current != state.two_fa_qr_secret:
                            raise ToolError('Khóa chữ và QR chưa khớp; kiểm tra máy này')
                        state.two_fa_secret = current
                        break
                    previous = current
                    if stop.wait(.4):
                        raise ToolError('Đã dừng máy này')
                if not state.two_fa_secret and state.two_fa_qr_secret:
                    state.two_fa_secret = state.two_fa_qr_secret
                if not state.two_fa_secret:
                    raise ToolError('Chưa đọc được khóa 2FA khớp hai lần; kiểm tra máy này')
            for _ in range(2):
                if state.two_fa_otp_sent and state.two_fa_otp_period is None:
                    raise ToolError('Không giữ được mốc mã 2FA đã nhập; kiểm tra máy này')
                if (state.two_fa_otp_sent and state.two_fa_otp_period is not None and
                        int(time.time()) // 30 != state.two_fa_otp_period):
                    _clear_expired_totp(phone, state, deadline, stop)
                if not state.two_fa_otp_sent:
                    now = time.time()
                    remaining = 30 - now % 30
                    if remaining < 12 and stop.wait(remaining + .1):
                        raise ToolError('Đã dừng máy này')
                    state.two_fa_otp_period = int(time.time()) // 30
                code = totp_code(state.two_fa_secret, timestamp=state.two_fa_otp_period * 30)
                _type_once(phone, deadline, stop, state, 'otp', code)
                if int(time.time()) // 30 != state.two_fa_otp_period:
                    continue
                _dismiss_keyboard(phone, deadline, stop)
                _, target = _wait_target(phone, 'Verify OTP and continue', deadline, stop)
                if int(time.time()) // 30 == state.two_fa_otp_period:
                    break
            else:
                raise ToolError('Mã 2FA liên tục hết hạn; giữ màn để kiểm tra')
        else:
            nodes, _ = _wait_target(phone, "Don't require OTP on this browser", deadline, stop)
            target, checked = _checkbox(phone, nodes, deadline, stop)
            if checked:
                state.two_fa_setup_done.add(number)
                return
        if number in state.two_fa_setup_sent:
            raise ToolError('Thao tác trước chưa xác nhận; kiểm tra màn rồi Tiếp tục')
        if stop.is_set():
            raise ToolError('Đã dừng máy này')
        if state.morelogin_country_fallback or number not in {3, 4}:
            _foreground(phone, deadline)
        if number == 3 and state.two_fa_security_sms_requested_at is None:
            state.two_fa_security_sms_requested_at = time.monotonic()
        state.two_fa_setup_sent.add(number)
        if number in {12, 13, 14, 15, 16, 17, 18} or state.morelogin_country_fallback or number in {3, 4}:
            try:
                _tap(phone, target, deadline)
            except ToolError as exc:
                if number in {3, 4} and not state.morelogin_country_fallback:
                    deadline.recovering('Cú chọn chưa xác nhận · đang đọc lại màn')
                    (_wait_security_destination if number == 3 else _wait_password_destination)(
                        phone, state, deadline, stop)
                    state.two_fa_setup_done.add(number)
                    return
                action = {12: 'ô lựa chọn OTP', 13: 'nút bật 2FA',
                          14: 'tab hình người', 15: 'tab ba gạch',
                          16: 'Shop by Department', 17: 'Books',
                          18: 'See all deals'}.get(number, names[number - 1])
                raise ToolError(f'Đã gửi {action} nhưng chưa xác nhận được thao tác; kiểm tra máy này') from exc
        else:
            _tap_for_transition(phone, target, deadline)
        if number == 3 and not state.morelogin_country_fallback:
            _wait_security_destination(phone, state, deadline, stop)
        if number == 4 and not state.morelogin_country_fallback:
            _wait_password_destination(phone, state, deadline, stop)
        state.two_fa_setup_done.add(number)

    return tuple(PostMenuStep(f'2FA {i:02d} · {name}',
                              lambda job, deadline, stop, n=i: run(n, job, deadline, stop))
                 for i, name in enumerate(names, 1))
