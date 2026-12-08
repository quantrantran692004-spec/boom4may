"""TOTP calculation and shared app 2FA setup extension point."""
from __future__ import annotations

import base64
import binascii
import hashlib
import hmac
import re
import struct
import time

from .core import ToolError
from .post_menu import PostMenuStep, RegistrationState


class TwoFASetupPending(ToolError):
    """Setup has not been implemented because its screens are not yet known."""

    awaiting_guidance = True


def totp_code(secret: str, *, timestamp: float | None = None) -> str:
    """Calculate the standard six-digit, 30-second TOTP without exposing the key."""
    normalized = re.sub(r"[\s-]+", "", secret).upper().rstrip("=")
    if not normalized or not re.fullmatch(r"[A-Z2-7]+", normalized):
        raise ToolError("Khóa 2FA không hợp lệ; kiểm tra lại khóa của máy này")
    try:
        key = base64.b32decode(normalized + "=" * (-len(normalized) % 8))
    except (binascii.Error, ValueError) as exc:
        raise ToolError("Khóa 2FA không hợp lệ; kiểm tra lại khóa của máy này") from exc
    now = time.time() if timestamp is None else timestamp
    if now < 0:
        raise ValueError("Timestamp must be non-negative")
    digest = hmac.new(key, struct.pack(">Q", int(now) // 30), hashlib.sha1).digest()
    offset = digest[-1] & 15
    number = struct.unpack(">I", digest[offset:offset + 4])[0] & 0x7fffffff
    return f"{number % 1_000_000:06d}"


def build_two_fa_setup_steps(phone, state: RegistrationState) -> tuple[PostMenuStep, ...]:
    """Build the shared setup sequence for the given phone and its own state.

    Actions locate their current target rather than matching a reference image.
    """
    from .two_fa_setup_flow import build_steps
    return build_steps(phone, state)


def build_login_two_fa_checkpoint() -> PostMenuStep:
    """Stop after SMS entry for a login with a key until the next screen is known."""
    def wait_for_login_guidance(job, _deadline, _stop):
        if job.account and job.account.two_fa.strip():
            raise TwoFASetupPending("Đã nhập OTP; chờ hướng dẫn màn 2FA đăng nhập")

    return PostMenuStep("2FA · chờ sau OTP", wait_for_login_guidance)
