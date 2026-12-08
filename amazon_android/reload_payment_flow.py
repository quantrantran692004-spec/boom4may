"""Create-only gift card reload, card, and billing address, b32–b39."""
from __future__ import annotations

import math
import re
import time

from .account_flow import _bounds, _tap, _text, _visible
from .bulk_input import validate_card
from .cloud import cloud_adb
from .core import ToolError
from .marketplace_flow import _foreground, _read, _read_text_region
from .post_menu import AttemptDeadline, PostMenuStep


def _find(nodes, *labels):
    matches = {n['bounds']: n for n in nodes if _visible(n) and
               any(_text(n).rstrip(':') == label or _text(n).startswith(label)
                   for label in labels)}
    return next(iter(matches.values())) if len(matches) == 1 else None


def _card_option(nodes):
    """Find the card row, including OCR text split across adjacent lines."""
    direct = _find(nodes, 'add a credit or debit card')
    if direct is not None:
        return direct
    visible = [n for n in nodes if _visible(n) and _text(n)]
    candidates = {}
    for first in visible:
        first_text = _text(first)
        if not (first_text.startswith('add a credit') or first_text == 'add a'):
            continue
        x1, y1, x2, y2 = _bounds(first)
        for second in visible:
            if second is first:
                continue
            a1, b1, a2, b2 = _bounds(second)
            combined = ' '.join((first_text, _text(second)))
            if (combined != 'add a credit or debit card' or
                    b1 < y1 or b1 > y2 + max(10, (y2 - y1) * 2) or
                    min(x2, a2) <= max(x1, a1)):
                continue
            bounds = f'[{min(x1,a1)},{y1}][{max(x2,a2)},{b2}]'
            candidates[bounds] = {'bounds': bounds}
    return next(iter(candidates.values())) if len(candidates) == 1 else None


def _target_crop(labels):
    if 'reload balance' in labels:
        return (.15, .85)
    if 'buy now' in labels:
        return (.30, .95)
    if 'add a credit or debit card' in labels:
        return (.20, .65)
    if 'add and continue' in labels:
        return (.30, .80)
    if 'use this address' in labels:
        return (.05, .50)
    return None


def _read_until(phone, deadline, stop, *labels, attempts=5):
    crop = _target_crop(labels)
    card_search = 'add a credit or debit card' in labels
    def select(nodes):
        return _card_option(nodes) if card_search else _find(nodes, *labels)
    for attempt in range(attempts):
        if stop.is_set():
            raise ToolError('Đã dừng máy này')
        # Search only the part of the current image where this label appears.
        # Its bounds remain in full-screen coordinates for the immediate tap.
        if crop is not None:
            try:
                nodes = _read_text_region(phone, deadline, stop, crop)
                target = select(nodes)
                if target:
                    return nodes, target
            except ToolError:
                if stop.is_set():
                    raise
        if card_search and attempt in {0, 2}:
            # The row can move above/below the original fixed crop. Re-read
            # the whole live screen; if the per-phone OCR worker is failing,
            # try the direct screenshot reader as an independent fallback.
            for direct in (False, True):
                try:
                    nodes = _read_text_region(phone, deadline, stop, (.05, .95),
                                              direct_visual=direct)
                    target = select(nodes)
                    if target is not None:
                        return nodes, target
                except ToolError:
                    if stop.is_set():
                        raise
        # A single cropped miss returns to the calling step so it can scroll
        # again without a full-screen or native WebView read.
        if crop is None or ('reload balance' in labels and attempts != 1):
            for visual in ((True, False) if attempt == 0 else (() if crop else (True,))):
                try:
                    nodes = _read(phone, AttemptDeadline(min(12, deadline.remaining()),
                                  notice=deadline.notice), stop, visual=visual)
                    target = _find(nodes, *labels)
                    if target:
                        return nodes, target
                except ToolError:
                    if stop.is_set():
                        raise
        deadline.recovering('Màn đang tải; đọc lại chữ đang hiện')
        if attempt + 1 < attempts and stop.wait(min(.5, deadline.remaining())):
            raise ToolError('Đã dừng máy này')
    raise ToolError('Chưa thấy mục cần bấm trên màn hiện tại; giữ bước máy này')


def _swipe(phone, deadline, *, short=False):
    _foreground(phone, deadline)
    result = cloud_adb(phone, 'shell', 'wm', 'size', timeout=4).stdout
    sizes = re.findall(r'(?:Physical|Override) size:\s*(\d+)x(\d+)', result)
    if not sizes:
        raise ToolError('Chưa đọc được kích thước màn hình để cuộn')
    width, height = map(int, sizes[-1])
    cloud_adb(phone, 'shell', 'input', 'swipe', str(width // 2),
              str(round(height * (.72 if short else .78))), str(width // 2),
              str(round(height * (.43 if short else .24))),
              '700' if short else '850', timeout=5)


def _card_parts(job):
    if job is None or job.account is None or not job.account.card:
        raise ToolError('Máy này chưa có thẻ để nhập; giữ b38')
    number, month, year = validate_card(job.account.card).split('|')
    return number, f'{int(month):02d}/{year[-2:]}', job.account.full_name.strip()


def _adopt_visible_card_fields(nodes, job, state):
    """Retain only card values visibly matching this machine's account."""
    if job is None or job.account is None or not job.account.card:
        return
    try:
        number, expiry, name = _card_parts(job)
    except ToolError:
        return
    labels = ('card number', 'expiration date', 'name on card')
    headings = [_find(nodes, label) for label in labels]
    for index, heading in enumerate(headings):
        if heading is None:
            continue
        top = _bounds(heading)[1]
        next_heading = headings[index + 1] if index < 2 else _find(nodes, 'add and continue')
        bottom = _bounds(next_heading)[1] if next_heading is not None else top + 140
        values = [_text(n) for n in nodes if _visible(n) and n is not heading and
                  top <= _bounds(n)[1] < bottom]
        if index == 0:
            matched = any(re.sub(r'\D', '', text) == number or
                          (re.sub(r'\D', '', text) == number[-4:] and
                           any(marker in text for marker in ('*', '•', '●', 'xxxx', 'ending')))
                          for text in values)
        elif index == 1:
            matched = any(re.sub(r'\D', '', text) == re.sub(r'\D', '', expiry)
                          for text in values)
        else:
            matched = bool(name) and any(' '.join(text.split()).casefold() ==
                                         ' '.join(name.split()).casefold() for text in values)
        if matched:
            state.reload_card_fields_sent.add(index)


def _field_target(nodes, label, next_label, placeholders):
    headings = [n for n in nodes if _visible(n) and _text(n).rstrip(':') == label]
    heading = min(headings, key=lambda n: _bounds(n)[1]) if headings else None
    following = _find(nodes, next_label) if next_label else None
    if heading is None:
        return None
    x1, _, x2, bottom = _bounds(heading)
    next_top = _bounds(following)[1] if following else bottom + 105
    if next_top - bottom < 18:
        return None
    candidates = [n for n in nodes if _visible(n) and
                  bottom <= _bounds(n)[1] < next_top and
                  any(_text(n).startswith(p) for p in placeholders)]
    distinct = {n['bounds']: n for n in candidates}
    if len(distinct) == 1:
        return next(iter(distinct.values()))
    if distinct:
        return None
    # OCR can miss faint placeholders. Tap inside the single row below its label.
    x = (x1 + x2) // 2
    y = bottom + min(30, (next_top - bottom) // 2)
    return {'bounds': f'[{x-1},{y-1}][{x+1},{y+1}]'}


def _input(phone, target, value, deadline, stop):
    _foreground(phone, deadline)
    if stop.is_set():
        raise ToolError('Đã dừng máy này')
    _tap(phone, target, deadline)
    # Give the card WebView time to accept each character.
    for offset, char in enumerate(value):
        if offset and stop.wait(min(.4, deadline.remaining())):
            raise ToolError('Đã dừng máy này')
        if stop.is_set():
            raise ToolError('Đã dừng máy này')
        piece = '%s' if char == ' ' else char
        cloud_adb(phone, 'shell', 'input', 'text', piece,
                  timeout=max(5, math.ceil(min(15, deadline.remaining()))))


def _add_button(phone, deadline, stop):
    # The keyboard can cover the button after Name on card. Dismiss only the
    # visible IME, then locate the button on the current screen image.
    from .account_flow import _keyboard_visible

    if _keyboard_visible(phone, deadline):
        if stop.is_set():
            raise ToolError('Đã dừng máy này')
        _foreground(phone, deadline)
        cloud_adb(phone, 'shell', 'input', 'keyevent', 'KEYCODE_BACK',
                  timeout=max(1, math.ceil(min(5, deadline.remaining()))))
    for attempt in range(5):
        if stop.is_set():
            raise ToolError('Đã dừng máy này')
        nodes = _read_text_region(phone, deadline, stop, (.30, .80))
        target = _find(nodes, 'add and continue')
        if target:
            return target
        if attempt < 4 and stop.wait(min(.35, deadline.remaining())):
            raise ToolError('Đã dừng máy này')
    raise ToolError('b38: chưa thấy Add and continue; giữ bước máy này')


def build_reload_payment_steps(phone, state):
    def step(number, job, outer, stop):
        if number in state.reload_completed:
            return
        if number == 32:
            if state.flow_mode == 'login' and state.login_followup == 'card_only':
                if 22 not in state.marketplace_completed:
                    raise ToolError('Chưa hoàn tất b22 trên máy này')
            elif 31 not in state.create_address_completed:
                raise ToolError('Chưa bấm hình người ở b31')
        elif number - 1 not in state.reload_completed and not (
                number == 36 and 34 in state.reload_completed):
            raise ToolError(f'Chưa xong bước trước b{number}')
        deadline = AttemptDeadline(min(120, outer.remaining()), notice=outer.notice)
        if number == 32:
            if not (state.flow_mode == 'login' and state.login_followup == 'card_only'):
                tapped_at = state.create_address_person_tapped_at
                if tapped_at is None:
                    tapped_at = state.create_address_person_tapped_at = time.monotonic()
                remaining = max(0, tapped_at + 2.5 - time.monotonic())
                if stop.is_set() or (remaining and stop.wait(outer.allowance(remaining))):
                    raise ToolError('Đã dừng máy này')
            _swipe(phone, deadline)
        elif number == 33:
            for attempt in range(4):
                try:
                    _, target = _read_until(phone, deadline, stop,
                                            'reload balance', attempts=1)
                except ToolError:
                    if stop.is_set():
                        raise
                    if attempt == 3:
                        raise ToolError('b33: đã cuộn tìm nhưng chưa thấy Reload Balance')
                    deadline.recovering('b33: chưa thấy Reload Balance; cuộn xuống tìm tiếp')
                    _swipe(phone, deadline)
                    continue
                _foreground(phone, deadline)
                _tap(phone, target, deadline)
                break
        elif number == 34:
            # Reload Balance was tapped in b33. Scroll the new page immediately.
            _swipe(phone, deadline, short=True)
        elif number == 36:
            # Search only after the immediate b34 swipe; tap on the first match.
            for attempt in range(4):
                try:
                    _, target = _read_until(phone, deadline, stop,
                                            'buy now', attempts=1)
                except ToolError:
                    if stop.is_set():
                        raise
                    if attempt == 3:
                        raise ToolError('b36: đã cuộn tìm nhưng chưa thấy Buy Now')
                    deadline.recovering('b36: chưa thấy Buy Now; cuộn xuống tìm tiếp')
                    _swipe(phone, deadline, short=True)
                    continue
                _foreground(phone, deadline)
                _tap(phone, target, deadline)
                break
        elif number == 37:
            _, target = _read_until(phone, deadline, stop,
                                    'add a credit or debit card')
            _foreground(phone, deadline)
            _tap(phone, target, deadline)
        elif number == 38:
            number_text, expiry, name = _card_parts(job)
            if not name:
                raise ToolError('Máy này thiếu tên trên thẻ; giữ b38')
            fields = (('card number', 'expiration date', ('card number',), number_text),
                      ('expiration date', 'name on card', ('mm / yy', 'mm/yy'), expiry),
                      ('name on card', 'add and continue',
                       ('first and last name', 'name on card'), name))
            pending = [(index, field) for index, field in enumerate(fields)
                       if index not in state.reload_card_fields_sent]
            targets = {}
            if pending:
                for attempt in range(3):
                    if stop.is_set():
                        raise ToolError('Đã dừng máy này')
                    # Form position varies by phone and keyboard state. Keep
                    # every target from one fresh image before entering values.
                    reads = [((.05, .58), False), ((.05, .95), False)]
                    if attempt == 2:
                        reads.append(((.05, .95), True))
                    for crop, direct in reads:
                        try:
                            nodes = _read_text_region(
                                phone, AttemptDeadline(min(18, deadline.remaining()),
                                notice=outer.notice), stop, crop, direct_visual=direct)
                            targets = {index: _field_target(nodes, label, following, placeholders)
                                       for index, (label, following, placeholders, _) in pending}
                            if all(targets.values()):
                                break
                        except ToolError:
                            if stop.is_set():
                                raise
                    if targets and all(targets.values()):
                        break
                    if attempt < 2 and stop.wait(min(.5, deadline.remaining())):
                        raise ToolError('Đã dừng máy này')
                else:
                    missing = next(field[0] for index, field in pending if not targets.get(index))
                    raise ToolError(f'b38: chưa xác định được ô {missing} trên ảnh form; chưa nhập thẻ')
            for index, (_, _, _, value) in pending:
                target = targets[index]
                _input(phone, target, value, deadline, stop)
                state.reload_card_fields_sent.add(index)
            target = _add_button(phone, deadline, stop)
            _foreground(phone, deadline)
            _tap(phone, target, deadline)
        elif number == 39:
            _, target = _read_until(phone, deadline, stop, 'use this address')
            _tap(phone, target, deadline)
        state.reload_completed.add(number)

    return tuple(PostMenuStep(label, lambda job, deadline, stop, n=number:
                              step(n, job, deadline, stop)) for number, label in (
        (32, 'b32 cuộn cuối trang hình người'),
        (33, 'b33 Reload Balance'),
        (34, 'b34 cuộn ngay sau Reload Balance'),
        (36, 'b36 Buy Now'),
        (37, 'b37 thêm phương thức thanh toán'),
        (38, 'b38 nhập thẻ và Add and continue'),
        (39, 'b39 Use this address')))
