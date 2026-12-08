"""Non-secret desktop preferences."""
from __future__ import annotations

import json
import os
from dataclasses import dataclass
from pathlib import Path

from .core import ToolError
from .profile_registry import default_path


CHANGE_US_FROM_START = "change_us_from_start"
REG_BY_WEB = "reg_by_web"
LOGIN_BY_WEB = "login_by_web"
WEB_FLOW_MODES = frozenset({REG_BY_WEB, LOGIN_BY_WEB})


@dataclass(frozen=True)
class AppSettings:
    start_group_size: int = 1
    hide_profile_creation: bool = False
    account_flow_mode: str = "create"
    login_followup: str = "none"
    pause_before_b13: bool = False
    two_fa_enabled: bool = False
    morelogin_enabled: bool = False

    def __post_init__(self) -> None:
        if not 1 <= self.start_group_size <= 12:
            raise ToolError("Số máy tự Start khi Chạy mẻ phải từ 1 đến 12")
        if not isinstance(self.hide_profile_creation, bool):
            raise ToolError("Tùy chọn ẩn cửa sổ tạo Profile không hợp lệ")
        if not isinstance(self.pause_before_b13, bool):
            raise ToolError("Tùy chọn dừng trước b13 không hợp lệ")
        if not isinstance(self.two_fa_enabled, bool):
            raise ToolError("Tùy chọn 2FA không hợp lệ")
        if not isinstance(self.morelogin_enabled, bool):
            raise ToolError("Tùy chọn MoreLogin không hợp lệ")
        if (not isinstance(self.account_flow_mode, str) or
                self.account_flow_mode not in {"create", "login", CHANGE_US_FROM_START,
                                               *WEB_FLOW_MODES}):
            raise ToolError("Chế độ luồng không hợp lệ")
        if (not isinstance(self.login_followup, str) or
                self.login_followup not in {"none", "address_and_card", "card_only"}):
            raise ToolError("Tùy chọn sau Đăng nhập không hợp lệ")
        if self.account_flow_mode != "login" and self.login_followup != "none":
            raise ToolError("Tùy chọn thêm địa chỉ/thẻ cần bật Đăng nhập Amazon")


def settings_path() -> Path:
    return default_path().with_name("settings.json")


def load_settings(path: Path | None = None) -> AppSettings:
    source = path or settings_path()
    if not source.exists():
        return AppSettings()
    try:
        data = json.loads(source.read_text(encoding="utf-8"))
        return AppSettings(int(data["start_group_size"]),
                           data.get("hide_profile_creation", False),
                           data.get("account_flow_mode", "create"),
                           data.get("login_followup", "none"),
                           data.get("pause_before_b13", False),
                           data.get("two_fa_enabled", False),
                           data.get("morelogin_enabled", False))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise ToolError("Không đọc được Settings; kiểm tra settings.json") from exc


def save_settings(settings: AppSettings, path: Path | None = None) -> None:
    target = path or settings_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    temp = target.with_name(f"{target.name}.{os.getpid()}.tmp")
    try:
        temp.write_text(json.dumps({
            "start_group_size": settings.start_group_size,
            "hide_profile_creation": settings.hide_profile_creation,
            "account_flow_mode": settings.account_flow_mode,
            "login_followup": settings.login_followup,
            "pause_before_b13": settings.pause_before_b13,
            "two_fa_enabled": settings.two_fa_enabled,
            "morelogin_enabled": settings.morelogin_enabled,
        }),
                        encoding="utf-8")
        os.replace(temp, target)
    finally:
        temp.unlink(missing_ok=True)
