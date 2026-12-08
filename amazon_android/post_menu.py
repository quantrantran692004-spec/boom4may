"""Per-phone workflow control after Amazon's Browse menu is open.

The Amazon screen steps are intentionally supplied later. Every step must
inspect the current UI before acting so a manual fix can be resumed safely.
"""
from __future__ import annotations

import math
import re
import shlex
import threading
import time
from dataclasses import dataclass, field
from typing import Callable

from .cloud import CloudPhone, cloud_adb
from .core import ToolError
from .runner import RunJob
from .settings import CHANGE_US_FROM_START, WEB_FLOW_MODES


class RecoverableStepError(ToolError):
    """Observation/locator failure eligible for a checked, same-step retry."""


class _MoreLoginB7ReadStop(ToolError):
    terminal = True


class _CombinedStop:
    """Wake a phone's waits for either its own stop or the batch stop."""

    def __init__(self, batch: threading.Event, phone: threading.Event) -> None:
        self.batch = batch
        self.phone = phone

    def is_set(self) -> bool:
        return self.batch.is_set() or self.phone.is_set()

    def wait(self, timeout: float | None = None) -> bool:
        until = None if timeout is None else time.monotonic() + timeout
        while not self.is_set():
            remaining = float("inf") if until is None else until - time.monotonic()
            if remaining <= 0:
                break
            self.batch.wait(min(0.05, remaining))
        return self.is_set()


@dataclass(frozen=True)
class AttemptDeadline:
    seconds: int | None
    started: float = field(default_factory=time.monotonic)
    visual_until: dict[str, float] = field(default_factory=dict, compare=False, repr=False)
    notice: Callable[[str], None] | None = field(default=None, compare=False, repr=False)

    def recovering(self, message: str) -> None:
        if self.notice is not None:
            self.notice(message)

    def remaining(self) -> float:
        if self.seconds is None:
            return float('inf')
        return max(0.001, self.started + self.seconds - time.monotonic())

    def allowance(self, requested: float) -> float:
        """Give a wait only the time still available in this attempt."""
        if requested <= 0:
            raise ValueError("Requested wait must be positive")
        return min(requested, self.remaining())


StepAction = Callable[[RunJob, AttemptDeadline, threading.Event], None]
Progress = Callable[[int, str, str, str], None]


@dataclass(frozen=True)
class PostMenuStep:
    name: str
    action: StepAction
    within_attempt: bool = True


Reconcile = Callable[[int, RunJob, AttemptDeadline, threading.Event],
                     tuple[int, tuple[PostMenuStep, ...]] | None]
Route = Callable[[int, RunJob, AttemptDeadline, threading.Event], int | None]


@dataclass
class RegistrationState:
    """Keep dispatch markers when a phone's steps are rebound or rewound."""
    sms_requested_at: float | None = None
    sms_tap_attempts: int = 0
    code: str = field(default="", repr=False)
    create_pressed: bool = False
    create_flow_seen: bool = False
    name_input_value: str = field(default="", repr=False)
    name_password_input: str = field(default="", repr=False)
    login_jump_seen: bool = False
    login_otp_input_attempted: bool = False
    login_otp_confirmed: bool = False
    login_verify_pressed: bool = False
    login_verify_attempts: int = 0
    prefix_choices: dict[int, tuple[float, float]] = field(default_factory=dict, repr=False)
    prefix_completed: set[int] = field(default_factory=set, repr=False)
    prefix_view_until: dict[int, float] = field(default_factory=dict, repr=False)
    prefix_view_seconds: dict[int, float] = field(default_factory=dict, repr=False)
    prefix_scroll_at: dict[int, float] = field(default_factory=dict, repr=False)
    prefix_page_observed: set[int] = field(default_factory=set, repr=False)
    prefix_view_scrolled: set[int] = field(default_factory=set, repr=False)
    q7_prefix_started_at: dict[int, float] = field(default_factory=dict, repr=False)
    q7_prefix_view_until: dict[int, float] = field(default_factory=dict, repr=False)
    tail_choices: dict[int, str] = field(default_factory=dict, repr=False)
    tail_attempted: set[str] = field(default_factory=set, repr=False)
    tail_completed: set[int] = field(default_factory=set, repr=False)
    flow_mode: str = "auto"
    login_followup: str = "none"
    pause_before_b13: bool = False
    two_fa_enabled: bool = False
    two_fa_setup_skip: bool | None = None
    two_fa_setup_done: set[int] = field(default_factory=set, repr=False)
    two_fa_setup_sent: set[int] = field(default_factory=set, repr=False)
    two_fa_orders_recovery: str = ''
    two_fa_history_recovery: str = ''
    two_fa_passkey_recovery: str = ''
    two_fa_security_sms_requested_at: float | None = None
    two_fa_security_sms_code: str = field(default='', repr=False)
    two_fa_security_sms_sent: bool = False
    two_fa_security_sms_input_done: bool = False
    two_fa_security_sms_submit_sent: bool = False
    two_fa_secret: str = field(default="", repr=False)
    two_fa_qr_secret: str = field(default="", repr=False)
    two_fa_secret_published: bool = False
    two_fa_password_sent: bool = False
    two_fa_password_input_done: bool = False
    two_fa_existing_password: bool = False
    two_fa_otp_sent: bool = False
    two_fa_otp_input_done: bool = False
    two_fa_otp_period: int | None = None
    b13_pause_reached: bool = False
    prefix_attempted: set[str] = field(default_factory=set, repr=False)
    tail_view_until: dict[int, float] = field(default_factory=dict, repr=False)
    tail_viewed: set[int] = field(default_factory=set, repr=False)
    tail_scroll_at: dict[int, float] = field(default_factory=dict, repr=False)
    tail_page_scrolled: set[int] = field(default_factory=set, repr=False)
    tail_back_sent: set[int] = field(default_factory=set, repr=False)
    tail_menu_wait_started: dict[int, float] = field(default_factory=dict, repr=False)
    manual_sms_completed: bool = False
    marketplace_completed: set[int] = field(default_factory=set, repr=False)
    marketplace_person_tapped_at: float | None = None
    marketplace_done_sent: bool = False
    marketplace_done_confirmed: bool = False
    marketplace_done_attempts: int = 0
    marketplace_done_at: float | None = None
    early_us_menu_until: float | None = None
    early_us_initial_person_tapped_at: float | None = None
    early_us_selected_sent: bool = False
    early_us_done_sent: bool = False
    early_us_person_tapped_at: float | None = None
    early_us_phone_continue_sent: bool = False
    early_us_proceed_sent: bool = False
    early_us_name_continue_sent: bool = False
    early_us_sms_requested_at: float | None = None
    early_us_create_sent: bool = False
    early_us_back_attempts: int = 0
    early_us_passkey_sent: bool = False
    create_address_completed: set[int] = field(default_factory=set, repr=False)
    create_address_wait_until: dict[int, float] = field(default_factory=dict, repr=False)
    create_address_account_taps: int = 0
    create_address_account_tapped_at: float | None = None
    create_address_prefix: str | None = field(default=None, repr=False)
    create_address_proxy_prefix: str | None = field(default=None, repr=False)
    create_address_prefix_sent: bool = False
    create_address_prefix_sent_at: float | None = None
    create_address_prefix_attempts: int = 0
    create_address_street_bounds: str | None = None
    create_address_suggestion_tapped_at: float | None = None
    create_address_submit_attempts: int = 0
    create_address_submit_sent_at: float | None = None
    create_address_saved_at: float | None = None
    create_address_person_tapped_at: float | None = None
    reload_completed: set[int] = field(default_factory=set, repr=False)
    reload_card_fields_sent: set[int] = field(default_factory=set, repr=False)
    country_reverse_started: bool = False
    country_reverse_swipes: int = 0
    morelogin_country_fallback: bool = False
    morelogin_b7_continue_sent: bool = False
    morelogin_b7_continue_attempts: int = 0
    web_sms_requested_at: float | None = None
    web_create_sent: bool = False
    web_browse_home_ready: bool = False
    web_browse_home_scrolls: int = 0
    web_browse_home_done: bool = False
    web_browse_tap_sent: bool = False
    web_browse_source_body: tuple[str, ...] = field(default_factory=tuple, repr=False)
    web_browse_load_until: float | None = None
    web_browse_product_seen: bool = False
    web_browse_product_scrolls: int = 0
    web_browse_view_until: float | None = None
    web_browse_back_sent: bool = False
    web_browse_return_scrolls: int = 0
    web_browse_done: bool = False
    web_post_scrolls: int = 0
    web_post_retry_scrolls: int = 0
    web_post_tap_sent: bool = False
    web_post_source_body: tuple[str, ...] = field(default_factory=tuple, repr=False)
    web_post_load_until: float | None = None
    web_post_product_key: str = ""
    web_post_duplicate: bool = False
    web_post_back_sent: bool = False
    web_post_product_scrolls: int = 0
    web_post_view_until: float | None = None
    web_post_done: bool = False
    web_address_completed: set[int] = field(default_factory=set, repr=False)
    web_address_tap_sent: set[int] = field(default_factory=set, repr=False)
    web_address_back_sent: bool = False
    web_address_return_scrolls: int = 0
    web_address_prefix_sent: bool = False
    web_address_suggestion_sent: bool = False
    resume_sms_needs_code: bool = field(default=False, repr=False)


@dataclass
class PostMenuSession:
    batch_id: str
    index: int
    profile_name: str
    menu_opened_at: float | None = None
    next_step: int = 0
    attempts: int = 0
    state: str = "READY"
    menu_route: str = ""
    last_error: str = ""
    registration: RegistrationState = field(default_factory=RegistrationState,
                                             repr=False)
    bound_serial: str = ""
    _lock: threading.Lock = field(default_factory=threading.Lock, repr=False)

    def run(self, job: RunJob, steps: tuple[PostMenuStep, ...],
            emit: Progress, stop: threading.Event,
            reconcile: Reconcile | None = None,
            route: Route | None = None,
            stop_after_step: threading.Event | None = None) -> None:
        """Run this phone only; errors pause at the same step for manual repair."""
        if not steps:
            raise ValueError("Post-menu steps have not been supplied")
        if (job.batch_id, job.index) != (self.batch_id, self.index):
            raise ValueError("Job does not belong to this phone session")
        with self._lock:
            if self.state not in {"READY", "PAUSED"}:
                return
            was_paused = self.state == "PAUSED"
            self.attempts += 1
            deadline = AttemptDeadline(
                None,
                notice=lambda message: emit(self.index, message, "post_running", self.profile_name))
            self.state = "RUNNING"
            self.last_error = ""
        emit(self.index,
             f"{self.profile_name} · đang xử lý liên tục từ bước hiện tại",
             "post_running", self.profile_name)

        def at_create_b13() -> bool:
            return (self.registration.flow_mode == "create" and
                    self.registration.pause_before_b13 and
                    self.next_step < len(steps) and
                    steps[self.next_step].name.startswith("b13 "))

        def pause_if_requested() -> bool:
            if stop_after_step is None or not stop_after_step.is_set() or stop.is_set():
                return False
            with self._lock:
                if at_create_b13():
                    self.registration.b13_pause_reached = True
                self.state = "PAUSED"
                self.last_error = ""
            next_name = steps[self.next_step].name if self.next_step < len(steps) else "bước tiếp theo"
            emit(self.index, f"Đã dừng riêng {self.profile_name} · tiếp từ {next_name} khi bấm Tiếp tục",
                 "post_stopped", self.profile_name)
            return True

        active_stop = _CombinedStop(stop, stop_after_step) if stop_after_step is not None else stop
        if pause_if_requested():
            return
        if route is not None:
            try:
                target = route(self.next_step, job, deadline, active_stop)
                if target is not None:
                    if target < self.next_step or target >= len(steps):
                        raise ValueError("Invalid menu route")
                    if target > self.next_step:
                        with self._lock:
                            self.next_step = target
                        emit(self.index,
                             f"Menu dạng danh sách · đã xem Trang chủ, tiếp từ {steps[target].name}",
                             "post_running", self.profile_name)
            except Exception as exc:
                if pause_if_requested():
                    return
                reason = str(exc) if isinstance(exc, ToolError) else type(exc).__name__
                step_name = steps[self.next_step].name
                with self._lock:
                    self.state = "PAUSED"
                    self.last_error = f"{step_name}: {reason}"
                emit(self.index,
                     f"Dừng tại {step_name}: {reason} · sửa trên máy rồi bấm Tiếp tục",
                     "post_paused", self.profile_name)
                return
        if was_paused and reconcile is not None:
            if pause_if_requested():
                return
            try:
                resumed = reconcile(self.next_step, job, deadline, active_stop)
                if resumed is not None:
                    target, replacement = resumed
                    if target < 0 or target >= len(steps) or len(replacement) != len(steps):
                        raise ValueError("Invalid resume step")
                    if (target > self.next_step and
                            self.registration.flow_mode not in {*WEB_FLOW_MODES, CHANGE_US_FROM_START} and any(not (
                            (re.match(r"b[123]\s", step.name) and
                             int(step.name.split(' ', 1)[0][1:]) in
                             self.registration.prefix_completed) or
                            re.match(r"b(?:[4-9]|10|11)[a-z]?(?:\s|$)", step.name) or
                            (re.match(r"b(?:12|13|14|15)\s", step.name) and
                             int(step.name.split(' ', 1)[0][1:]) in
                             self.registration.tail_completed) or
                            (re.match(r"b(?:1[6-9]|2[0-2])\s", step.name) and
                             int(step.name.split(' ', 1)[0][1:]) in
                             self.registration.marketplace_completed) or
                            (self.registration.flow_mode == 'create' or
                             self.registration.flow_mode == 'login' and
                             self.registration.login_followup != 'none') and re.match(
                                r"b(?:2[3-9]|3[0-9])(?:\s|$)", step.name))
                            for step in steps[self.next_step:target])):
                        raise ValueError("Cannot skip unverified steps on resume")
                    with self._lock:
                        self.next_step = target
                    steps = replacement
                    emit(self.index, f"Đọc lại màn hiện tại · tiếp từ {steps[target].name}",
                         "post_running", self.profile_name)
            except Exception as exc:
                if pause_if_requested():
                    return
                reason = str(exc) if isinstance(exc, ToolError) else type(exc).__name__
                step_name = steps[self.next_step].name
                with self._lock:
                    self.state = "PAUSED"
                    self.last_error = f"{step_name}: {reason}"
                emit(self.index,
                     f"Dừng tại {step_name}: {reason} · sửa trên máy rồi bấm Tiếp tục",
                     "post_paused", self.profile_name)
                return
        while self.next_step < len(steps):
            if pause_if_requested():
                return
            if (not stop.is_set() and at_create_b13() and
                    not self.registration.b13_pause_reached):
                with self._lock:
                    self.registration.b13_pause_reached = True
                    self.state = "PAUSED"
                    self.last_error = ""
                emit(self.index,
                     f"{self.profile_name} · đã xác nhận tài khoản, dừng trước b13; "
                     "bấm Tiếp tục để chạy tiếp",
                     "post_stopped", self.profile_name)
                return
            step = steps[self.next_step]
            recoveries = 0
            try:
                while True:
                    if pause_if_requested():
                        return
                    if stop.is_set():
                        raise ToolError("Đã dừng tự động hóa")
                    if step.within_attempt:
                        deadline.remaining()
                    action_deadline = deadline
                    try:
                        step.action(job, action_deadline, active_stop)
                        if step.within_attempt:
                            deadline.remaining()
                        break
                    except RecoverableStepError as exc:
                        if pause_if_requested():
                            return
                        # These actions re-read the screen before acting. Random
                        # tail visits also preserve completed taps across retries.
                        step_id = step.name.split(' ', 1)[0]
                        retryable = (bool(re.fullmatch(r'b[1-9][a-z]?', step_id)) or
                                     step_id in {'b13', 'b14', 'b15', 'b24'})
                        if not retryable or stop.is_set():
                            raise
                        recoveries += 1
                        if (self.registration.morelogin_country_fallback and step_id == 'b7'
                                and recoveries >= 5):
                            raise _MoreLoginB7ReadStop(
                                f"Chưa tìm được Continue sau khi đọc lại 5 lần: {exc}") from exc
                        if recoveries == 1 or recoveries % 20 == 0:
                            emit(self.index,
                                 f"{step.name} · đang đợi màn hình rồi tự đọc lại ({recoveries})",
                                 "post_running", self.profile_name)
                        message = (f"{step.name} · màn hình chưa sẵn sàng, "
                                   f"đang đợi rồi tự đọc lại ({recoveries})")
                        if recoveries == 1 or recoveries % 20 == 0:
                            deadline.recovering(message)
                        active_stop.wait(min(2.0, 0.25 * recoveries))
            except Exception as exc:
                if pause_if_requested():
                    return
                reason = str(exc) if isinstance(exc, ToolError) else type(exc).__name__
                retryable = bool(re.fullmatch(r'b[1-9][a-z]?', step.name.split(' ', 1)[0]))
                if self.registration.morelogin_country_fallback and step.name.startswith('b7 '):
                    retryable = False  # Keep the actual reason and let this phone be repaired.
                if retryable and not stop.is_set() and not getattr(exc, "terminal", False):
                    recoveries += 1
                    if recoveries == 1 or recoveries % 20 == 0:
                        message = (f"{step.name} · lần xử lý chưa thành công ({reason}); "
                                   f"đang đợi rồi tự kiểm tra lại ({recoveries})")
                        emit(self.index, message, "post_running", self.profile_name)
                    active_stop.wait(min(2.0, 0.25 * recoveries))
                    continue
                with self._lock:
                    self.state = "PAUSED"
                    self.last_error = f"{step.name}: {reason}"
                suffix = "" if getattr(exc, "awaiting_guidance", False) else " · sửa trên máy rồi bấm Tiếp tục"
                emit(self.index,
                     f"Dừng tại {step.name}: {reason}{suffix}",
                     "post_paused", self.profile_name)
                return
            with self._lock:
                self.next_step += 1
            emit(self.index, f"Đã xong {step.name} · {self.profile_name}",
                 "post_running", self.profile_name)
        with self._lock:
            self.state = "DONE"
        emit(self.index, f"Đã xong các bước đã hướng dẫn · {self.profile_name}",
             "post_done", self.profile_name)


def type_characters(phone: CloudPhone, value: str, deadline: AttemptDeadline,
                    stop: threading.Event, *, key_delay: float = 0) -> None:
    """Send one Android text key event per character; never use clipboard/paste."""
    if any(ord(char) < 32 or ord(char) > 126 for char in value):
        raise ToolError("Trường có ký tự Android chưa gõ được; sửa trực tiếp trên máy")
    for position, char in enumerate(value, 1):
        if stop.is_set():
            raise ToolError("Đã dừng khi đang gõ")
        remaining = deadline.remaining()
        token = "%s" if char == " " else char
        command = f"input text {shlex.quote(token)}\n"
        result = cloud_adb(phone, "shell", input_text=command,
                           timeout=max(1, math.ceil(min(remaining, 10))),
                           check=False)
        if result.returncode:
            raise ToolError(f"Android không gõ được ký tự thứ {position}")
        if key_delay and position < len(value) and stop.wait(key_delay):
            raise ToolError("Đã dừng khi đang gõ")
