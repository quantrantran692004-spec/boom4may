"""Small standalone window for connecting to MoreLogin Cloud Phone."""
from __future__ import annotations

import queue
import sys
import threading
import tkinter as tk
from tkinter import ttk

from .cloud import MoreLoginError, list_cloud_phones

STATUSES = {0: "Mới", 1: "Tạo lỗi", 2: "Đã tắt", 3: "Đang mở", 4: "Đang chạy",
            5: "Đang đặt lại", 6: "Đang khởi động lại", 7: "Đang đổi máy"}


class CloudWindow:
    def __init__(self, root: tk.Tk):
        self.root = root
        root.title("MoreLogin · Cloud Phone")
        root.geometry("690x430")
        root.minsize(500, 300)
        self.queue: queue.Queue = queue.Queue()
        self.status = tk.StringVar(value="Đang kết nối MoreLogin…")
        self.token = tk.StringVar()
        frame = ttk.Frame(root, padding=16)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="MoreLogin Cloud Phone", font=("Segoe UI", 15, "bold")).pack(anchor="w")
        ttk.Label(frame, textvariable=self.status, wraplength=640).pack(anchor="w", pady=(7, 10))
        controls = ttk.Frame(frame)
        controls.pack(fill="x", pady=(0, 10))
        ttk.Label(controls, text="Token API (nếu bật xác thực):").pack(side="left")
        ttk.Entry(controls, textvariable=self.token, show="•", width=24).pack(side="left", padx=8)
        self.button = ttk.Button(controls, text="Kết nối / Làm mới", command=self.refresh)
        self.button.pack(side="left")
        self.table = ttk.Treeview(frame, columns=("name", "status"), show="headings")
        self.table.heading("name", text="Tên Cloud Phone")
        self.table.heading("status", text="Trạng thái")
        self.table.column("name", width=390)
        self.table.column("status", width=180)
        self.table.pack(fill="both", expand=True)
        ttk.Label(frame, text="Chỉ đọc danh sách. Các bước thao tác sẽ nối sau theo hướng dẫn.").pack(anchor="w", pady=(10, 0))
        self.refresh()
        root.after(100, self._poll)

    def refresh(self):
        self.button.configure(state="disabled")
        self.status.set("Đang kết nối MoreLogin…")
        token = self.token.get()
        def worker():
            try:
                self.queue.put((list_cloud_phones(token), None))
            except MoreLoginError as exc:
                self.queue.put((None, str(exc)))
            except Exception:
                self.queue.put((None, "Không đọc được danh sách Cloud Phone"))
        threading.Thread(target=worker, daemon=True).start()

    def _poll(self):
        try:
            phones, error = self.queue.get_nowait()
        except queue.Empty:
            pass
        else:
            self.button.configure(state="normal")
            if error:
                self.status.set(error)
            else:
                self.table.delete(*self.table.get_children())
                for phone in phones:
                    self.table.insert("", "end", values=(phone.name, STATUSES.get(phone.status, "Không rõ")))
                self.status.set(f"Đã kết nối MoreLogin · {len(phones)} Cloud Phone" if phones else
                                "Đã kết nối MoreLogin · chưa có Cloud Phone trong tài khoản/team hiện tại")
        self.root.after(100, self._poll)


def main():
    if "--check" in sys.argv:
        try:
            phones = list_cloud_phones()
        except MoreLoginError as exc:
            print(f"Connection failed: {exc}".encode(sys.stdout.encoding or "utf-8", errors="replace").decode(sys.stdout.encoding or "utf-8"))
            raise SystemExit(1) from None
        print(f"MoreLogin connected; cloud phones: {len(phones)}")
        return
    root = tk.Tk()
    CloudWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
