"""In-memory boundaries for one editable Swarmote batch."""
from __future__ import annotations

from dataclasses import dataclass, field
from uuid import uuid4

from .bulk_input import MAX_PROFILES
from .core import ToolError


@dataclass
class BatchDraft:
    batch_id: str = field(default_factory=lambda: uuid4().hex)
    proxy_count: int = 0
    account_count: int = 0
    locked: bool = False

    @property
    def count(self) -> int:
        # Keep newly pasted proxy and Amazon rows visible until both are filled.
        return max(1, self.account_count, min(self.proxy_count, MAX_PROFILES))

    def replace(self, kind: str, count: int) -> None:
        if self.locked:
            raise ToolError("Mẻ đã chạy; bấm Mẻ mới để nhập dữ liệu khác")
        self.extend(kind, count)

    def extend(self, kind: str, count: int) -> None:
        """Grow an in-memory draft without changing rows already launched."""
        limit = 100 if kind == "proxy" else MAX_PROFILES
        if not 1 <= count <= limit:
            raise ToolError("Danh sách proxy tối đa 100 dòng" if kind == "proxy"
                            else "Thông tin tài khoản cần 1–12 hàng")
        if kind == "proxy":
            if self.locked and count < self.proxy_count:
                raise ToolError("Không thể giảm số proxy của mẻ đang chạy")
            self.proxy_count = count
        elif kind == "account":
            if self.locked and count < self.account_count:
                raise ToolError("Không thể giảm số hàng Amazon của mẻ đang chạy")
            self.account_count = count
        else:
            raise ValueError("Unknown batch column")

    def validate(self, count: int) -> None:
        if self.proxy_count < count:
            raise ToolError(f"Cần ít nhất {count} proxy; hiện có {self.proxy_count}")
        if self.account_count not in {0, count}:
            raise ToolError(f"Thông tin Amazon có {self.account_count} hàng, cần {count} hàng")

    def new(self) -> "BatchDraft":
        return BatchDraft()
