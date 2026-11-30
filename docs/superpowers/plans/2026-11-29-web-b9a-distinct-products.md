# Web b9a Distinct Products Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task by task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Sau b9, 12 máy Reg bằng web mở và xem 12 sản phẩm Amazon khác nhau trong cùng mẻ.

**Architecture:** `web_reg_flow.py` dùng bộ đọc ảnh và thao tác Browser đã có. Một sổ giữ chỗ ASIN có khóa chung theo `batch_id`; `RegistrationState` giữ tiến độ b9a từng máy. `PostMenuSession` tiếp tục tại b9a sau Dừng/Tiếp tục.

**Tech Stack:** Python, unittest, ADB giả trong `tests/test_web_browse.py`.

**Spec:** `docs/superpowers/specs/2026-11-29-web-b9a-distinct-products-design.md`

## Global Constraints

- Không chạm lại Create hoặc sản phẩm khi chưa xác nhận cú chạm trước; không reset phiên tool đang mở.
- Không suy diễn màn sau b9: chỉ thao tác khi ảnh hiện tại xác nhận Amazon storefront; dừng ở b9a nếu màn khác.
- Không ghi SĐT, OTP, URL riêng hoặc ảnh màn vào test/tài liệu.

## Review Focus

- Hai máy đồng thời mở cùng ASIN: chỉ một máy giữ chỗ; máy kia Back một lần và tìm tiếp.
- Dừng sau tap hoặc Back: Tiếp tục không gửi lại thao tác đã gửi.
- Form OTP, trang ngoài Amazon, hộp hệ thống hoặc thiếu ASIN: không cuộn/chạm mù.
- Màn khác kích thước và sản phẩm khác vị trí: chọn theo ảnh hiện hành, không theo tên hoặc tọa độ mẫu.
- Cuộn trang chi tiết rồi dừng: Tiếp tục chỉ xem nốt thời gian, không cuộn lại.

## Task 1: State, reservation and live page guards

**Files:** `amazon_android/post_menu.py`, `amazon_android/web_reg_flow.py`, `tests/test_web_browse.py`

- [ ] Viết test đỏ cho trạng thái riêng, ASIN URL và giữ chỗ đồng thời theo mẻ.
- [ ] Chạy test để thấy lỗi đúng yêu cầu.
- [ ] Thêm các trường b9a trong `RegistrationState` và helper kiểm tra storefront/ASIN/giữ chỗ trong `web_reg_flow.py`.
- [ ] Chạy test xanh.

## Task 2: B9a and resume

**Files:** `amazon_android/web_reg_flow.py`, `tests/test_web_browse.py`, `tests/test_web_reg_flow.py`

- [ ] Viết test đỏ cho 12 máy, cuộn/tap/xem, trùng ASIN, Dừng/Tiếp tục và màn không hợp lệ.
- [ ] Chạy test để thấy lỗi đúng yêu cầu.
- [ ] Nối b9a sau b9; cập nhật `resume_web_index` để dấu Create luôn trỏ b9a. Giữ dấu trước thao tác và chỉ hoàn tất khi xem xong.
- [ ] Chạy test xanh và toàn bộ suite.

## Task 3: Bàn giao và đồng bộ

**Files:** `PROJECT_INDEX.md`, `PROJECT_HANDOFF.md`, `FLOW_PROGRESS.md`, `STEP_INVENTORY.md`

- [ ] Cập nhật mục cũ về Reg bằng web với b9a và giới hạn chứng cứ.
- [ ] Chạy `python -m graphify update .`, `python -m graphify tree`; xác nhận symbol và tiêu đề mới.
- [ ] Kiểm tra diff/status, commit đúng file, push `origin/main`, báo SHA.
