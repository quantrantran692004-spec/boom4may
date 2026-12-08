"""Read-only MoreLogin Cloud Phone connection, independent of the existing tool."""
from __future__ import annotations

import json
from dataclasses import dataclass
from urllib.error import HTTPError, URLError
from urllib.request import Request, build_opener, ProxyHandler


class MoreLoginError(Exception):
    pass


@dataclass(frozen=True)
class Phone:
    id: str
    name: str
    status: int | None


def list_cloud_phones(token: str = "") -> list[Phone]:
    """List every phone via the documented local, read-only endpoint."""
    opener = build_opener(ProxyHandler({}))
    phones: list[Phone] = []
    for page in range(1, 10001):
        headers = {"Content-Type": "application/json"}
        if token.strip():
            headers["Authorization"] = token.strip()
        request = Request("http://127.0.0.1:40000/api/cloudphone/page",
                          data=json.dumps({"pageNo": page, "pageSize": 100}).encode(),
                          headers=headers, method="POST")
        try:
            with opener.open(request, timeout=5) as response:
                payload = json.load(response)
        except HTTPError as exc:
            if exc.code in (401, 403):
                raise MoreLoginError("API yêu cầu token hoặc token không hợp lệ") from None
            raise MoreLoginError(f"MoreLogin trả lỗi HTTP {exc.code}") from None
        except (URLError, TimeoutError, OSError):
            raise MoreLoginError("Không kết nối được API; kiểm tra MoreLogin đang mở và API đã bật") from None
        except (ValueError, UnicodeError):
            raise MoreLoginError("Phản hồi MoreLogin không hợp lệ") from None
        if not isinstance(payload, dict) or payload.get("code") != 0:
            code = payload.get('code') if isinstance(payload, dict) else None
            safe_code = str(code) if isinstance(code, int) else 'không rõ'
            raise MoreLoginError(f"MoreLogin từ chối đọc danh sách (mã {safe_code}); kiểm tra MoreLogin rồi Tiếp tục")
        data = payload.get("data")
        if not isinstance(data, dict) or not isinstance(data.get("dataList"), list):
            raise MoreLoginError("Danh sách Cloud Phone từ MoreLogin không hợp lệ")
        rows = data["dataList"]
        for row in rows:
            if not isinstance(row, dict) or row.get("id") is None:
                raise MoreLoginError("Thông tin Cloud Phone không hợp lệ")
            phones.append(Phone(str(row["id"]), str(row.get("envName") or ""), row.get("envStatus")))
        try:
            pages = int(data["pages"])
        except (KeyError, TypeError, ValueError):
            raise MoreLoginError("Không đọc được số trang Cloud Phone") from None
        if page >= pages:
            return phones
    raise MoreLoginError("Số trang Cloud Phone vượt giới hạn")
