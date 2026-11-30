# Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện

Ngày 29/11/2026. Người dùng gửi tám ảnh b10–b17. Các vùng khoanh đỏ lần lượt là thanh `Deliver to … Update`, ô `Manage address book` (OCR tách thành `Manage address` và `Books`), `Add a new address`, `Enter an address manually`, ô `Street address`, gợi ý địa chỉ sau khi nhập số, ô vuông cạnh `Make this my default address`, và nút `Add address`. Ảnh b16–b17 chứa tên/SĐT nên chỉ ghi nhãn thao tác vào repository, không sao chép ảnh.

## Phương án

- Dùng lại nguyên bộ phân loại màn và tọa độ của luồng app: ít mã mới nhưng giao diện Browser khác, dễ dừng sai.
- Bấm tọa độ cố định từ tám ảnh: nhanh nhưng mỗi máy có kích thước/bố cục khác nhau.
- **Chọn:** dùng OCR trên ảnh hiện tại để tìm nhãn từng bước; chỉ xác định vùng tương ứng với nhãn hoặc placeholder và bấm. Không đòi tiêu đề trang, bộ nhãn phụ hoặc màn kế tiếp phải khớp ảnh mẫu. Vẫn chặn URL ngoài Amazon rõ ràng trước khi nhập và giữ dấu thao tác chưa chắc chắn để không bấm/gõ lặp.

## Kịch bản

1. Sau b9a, b10 tìm thanh địa chỉ giao hàng trên màn hiện tại. Nếu chưa có, chỉ từ sản phẩm b9a đã xác nhận mới Back một lần, giữ dấu Back và cuộn lên tìm thanh giao hàng; thấy chữ `Deliver to`/`Delivering to` kèm `Update` thì bấm.
2. B11 bấm `Manage address` trong ô quản lý địa chỉ; b12 bấm `Add a new address`; b13 bấm `Enter an address manually`. Mỗi bước ưu tiên nhãn hành động đang thấy, không kiểm bố cục toàn trang.
3. B14 bấm ô Street address theo placeholder ngay dưới nhãn; b15 nhập từng chữ số của prefix đúng máy giống luồng app (ưu tiên bốn số đầu mã bưu chính proxy, nếu thiếu dùng số dự phòng riêng), rồi bấm một gợi ý địa chỉ hiện ra. Không ghi địa chỉ đã chọn vào tài liệu.
4. B16 bấm đúng ô vuông bên trái `Make this my default address` một lần; b17 bấm `Add address` đang hiện. B17 kết thúc sau cú chạm, không đòi trang kết quả chưa được hướng dẫn.
5. Dấu Back, nhãn đã chạm, prefix đã gửi, gợi ý đã chọn và bước đã xong giữ trong `RegistrationState` từng máy. Nếu ADB báo không rõ cú chạm/gõ đã tới hay chưa, dừng tại bước đó; Tiếp tục đọc nhãn hiện tại, không gửi lặp mù. Không đẩy mã lên GitHub trong lượt này theo yêu cầu người dùng.

## Giới hạn

Ảnh chỉ là ví dụ giao diện một máy. B10–b17 chưa chạy trên 12 Swarmote thật, và chưa có ảnh màn sau b17. Mã/test không khẳng định địa chỉ đã lưu sau b17.
