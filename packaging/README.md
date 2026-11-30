# ZIP chạy độc lập trên Windows x64

Gửi file `dist/SwarmoteTool-Portable-Windows-x64-*.zip`. Người nhận tự cài Swarmote, giải nén **toàn bộ** ZIP rồi chạy `MO_TOOL.bat` trong thư mục vừa giải nén. Không cần Python hoặc pip cài sẵn; `KIEM_TRA.bat` kiểm tra tính toàn vẹn, OCR và browser khi cần. Khuyến nghị Windows 11 x64.

Gói có runtime CPython 3.12, thư viện trong môi trường dự án, mô hình RapidOCR và Chromium đúng revision của Playwright. Bộ dựng chỉ chép file đang được Git theo dõi; không chép `.local`, launcher riêng của máy nguồn, dữ liệu phiên hoặc Swarmote installer. `SOURCE_COMMIT.txt` ghi SHA nguồn. Cần đủ chỗ cho ZIP và bản giải nén.

Khi dựng gói, script kiểm tra SHA256 từng tệp, import/OCR và một trang browser offline. Máy nhận cần cài Swarmote cùng ADB của nó ở vị trí mặc định theo người dùng (`%LOCALAPPDATA%/Programs/Swarmote`). Chưa kiểm thử ZIP trên Windows sạch, nên nếu runtime trên máy nhận thiếu thư viện hệ thống, chạy `KIEM_TRA.bat` và gửi thông báo lỗi để xử lý.

Người nhận tự đăng nhập Swarmote, cần Internet và quyền dùng cloud phone/profile, cùng dữ liệu đầu vào/proxy của họ. Gói chứa mã nguồn, tài liệu và ảnh dự án đã được yêu cầu lưu trữ; không lấy cookies, dữ liệu đăng nhập hoặc profile Windows từ máy nguồn. Đóng gói không khắc phục hay xác nhận các lỗi tự động hóa đang tồn tại, không chứng minh 12 máy chạy hoàn chỉnh.

## Nguồn thành phần

- Chromium: [Playwright browsers](https://playwright.dev/python/docs/browsers). Mỗi phiên bản Playwright cần browser revision tương ứng.
- Giấy phép thư viện/Python/Chromium được giữ trong runtime và thư mục browser.

## Dựng lại

Sau khi commit thay đổi, chạy `.venv/Scripts/python.exe packaging/build_bundle.py` trên máy Windows x64 có CPython 3.12, dependencies của dự án và Chromium tương ứng tại `.test_tmp/bundle-browsers` hoặc cache Playwright. Script dừng nếu cây Git không sạch hoặc thiếu thành phần; không tự nhận bản cũ là tương thích.

`check_bundle.py` chỉ xác minh gói và runtime; không cài Swarmote, không tạo shortcut, không điều khiển điện thoại.
