# Kiểm tra độ phủ Graphify — cập nhật 29/11/2026

## Đã có trong graph

- Các module Python của tool, test và entry point `amazon_android/launcher.py` được lập chỉ mục bằng AST. Các hàm mới gồm `build_q1_steps`, `build_q2_steps`, `build_common_steps`, `_activate_manager`, `_profile_form_open`, `_unfiltered_single_page`, `validate_card` đã xuất hiện khi truy vấn graph.
- Lần cập nhật 26/11/2026 bằng `graphifyy` 0.9.97 qua `python -m graphify update .` và `python -m graphify tree` đã lập chỉ mục từ 134 file, cho 2.182 node và 7.600 cạnh; số cộng đồng và commit nguồn nằm trong `graphify-out/GRAPH_REPORT.md`. Graph có tiêu đề “Bỏ b16a — cập nhật 26/11/2026” trong `STEP_INVENTORY.md` và test chờ 10 giây ở b17; symbol `build_account_preview_step()` cũ đã biến mất.
- Các file Markdown có node file và tiêu đề. `STEP_INVENTORY.md` có các mốc P01–P08a, Q1/Q2 b1–b3, b4–b11, E01 và U01–U03 dưới dạng node tiêu đề; `MENU_ROUTING.md` ghi nhánh menu dạng danh sách. Nội dung trong đoạn văn vẫn phải đọc từ file gốc.
- `PROJECT_HANDOFF.md`, `FLOW_PROGRESS.md`, `AGENTS.md`, `ASSET_INDEX.md` và `SOURCE_INDEX.md` dẫn tới quy trình, mức kiểm chứng và các file Graphify bỏ qua.
- Lần cập nhật 29/11/2026 sau b9a đã chạy `python -m graphify update .` và `python -m graphify tree`; graph có 2.681 node, 9.455 cạnh; truy vấn trả node `b9a()` tại `amazon_android/web_reg_flow.py` và tiêu đề kịch bản `Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy`. Nội dung màn sau b9 do người dùng mô tả bằng lời, chưa có ảnh thật để Graphify hoặc OCR kiểm tra.
- Lần cập nhật tiếp ngày 29/11/2026 sau b10–b17: `python -m graphify update .` và `python -m graphify tree` tạo 2.752 node, 9.639 cạnh. Truy vấn xác nhận `b10()` trong `amazon_android/web_reg_flow.py` và tiêu đề kịch bản `Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện`; tám ảnh người dùng được OCR cục bộ, ảnh chứa dữ liệu cá nhân không được sao chép vào repository.
- Lần cập nhật 29/11/2026 sau mode `login_by_web`: `python -m graphify update .` và `python -m graphify tree` tạo 2.777 node, 9.736 cạnh. Truy vấn thấy `_login_submit_target()` trong `amazon_android/web_reg_flow.py` và `WebLoginFlowTests` trong `tests/test_web_login_flow.py`. Graph xác nhận cấu trúc mã/test, không chứng minh màn OTP hoặc Swarmote thật.

## Giới hạn đã xác nhận

- Graphify không phân tích trực tiếp `Launch Swarmote Tool.pyw` và `.gitignore`; `pyproject.toml` được thấy nhưng không tạo symbol. `SOURCE_INDEX.md` ghi vai trò từng file; `.pyw` gọi `amazon_android/launcher.py` để logic khởi chạy có node mã.
- Sáu PNG giao diện cũ chưa được trích xuất pixel; `ASSET_INDEX.md` liệt kê tên/kích thước. Hai mươi ba ảnh Amazon q1/q2 và một ảnh menu chung từ chat đã được sao chép vào `flow_images/` và ánh xạ ở `IMAGE_EVIDENCE.md`. Graphify chỉ có node tiêu đề/link của danh mục; phải mở ảnh gốc để xem pixel.
- Máy không có API key LLM hoặc Ollama cho Graphify trích xuất ngữ nghĩa tài liệu/ảnh. Graph chứa cấu trúc file, tiêu đề, liên kết và AST; không chứa từng câu chữ hay từng pixel. Cạnh INFERRED phải đối chiếu mã nguồn.
- Các ảnh hướng dẫn chưa đủ toàn bộ quy trình. Màn sau Create và b1–b3 của q5–q12 là mốc thiếu có chủ đích trong `STEP_INVENTORY.md`; không coi chúng là đã triển khai.

## Cách kiểm tra sau mỗi sửa đổi

1. Cập nhật `STEP_INVENTORY.md`, `FLOW_PROGRESS.md` và tài liệu máy liên quan nếu yêu cầu đổi.
2. Chạy `python -m graphify update .` rồi `python -m graphify tree` tại `D:\visua_code\bom4may`.
3. Đối chiếu file/symbol/tiêu đề mới với `graphify-out/graph.json`, rồi đọc file gốc khi cần chi tiết. `graphify.exe` hiện lỗi uv trampoline; dùng `python -m graphify`.
4. Chạy test bằng `.venv` của dự án. Kết quả gần nhất ngày 26/11/2026: 617 unittest PASS; đây là test mã, không chứng minh phiên tool đang mở đã nạp mã mới.
