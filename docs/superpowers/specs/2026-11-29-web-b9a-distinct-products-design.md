# Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy

Ngày 29/11/2026. B9 chỉ gửi cú chạm `Create your Amazon account`; b9a bắt đầu sau đó, trên màn Browser hiện hành của từng máy. Người dùng xác nhận trang đích là trang chủ web amazon.com với bố cục khác nhau theo máy. B9a cuộn tìm một sản phẩm, mở sản phẩm, cuộn xuống xem và kết thúc trên trang chi tiết. Không có yêu cầu Back sau khi xem.

## Phương án

- Chọn ngẫu nhiên sản phẩm đang hiện: nhanh nhưng hai máy có thể mở cùng hàng.
- Ấn định số lượt cuộn khác nhau theo máy: phân tán vị trí, nhưng cùng sản phẩm vẫn có thể xuất hiện trên nhiều trang chủ.
- **Chọn:** phân tán lượt cuộn, sau đó giữ chỗ mã ASIN đọc từ URL chi tiết trong mẻ. Khóa chung ngăn hai worker xác nhận cùng ASIN. Nếu trùng, Back có kiểm soát rồi cuộn tìm tiếp. Máy thiếu sản phẩm hoặc thiếu mã xác định dừng ở b9a để người dùng kiểm tra.

## Hành vi

1. Chỉ vào b9a khi đã lưu dấu b9 gửi Create. Đọc ảnh màn hiện tại; chỉ cuộn khi thấy URL Amazon và vùng `Search Amazon` trên trang chủ/danh sách, không còn form đăng ký, xác minh hoặc trang ngoài Amazon.
2. Mỗi máy bắt đầu ở độ sâu cuộn khác nhau theo số máy, dùng cú kéo chậm và đọc lại màn sau mỗi lượt. Chọn vùng giá/giảm giá của sản phẩm đang hiện như b2b; không bấm mua, thêm giỏ hay Sign in.
3. Đánh dấu trước cú chạm để Dừng/Tiếp tục không chạm lại khi ADB chưa xác nhận. Chờ trang chi tiết thực sự thay nội dung danh sách; lấy ASIN từ URL `/dp/…` hoặc `/gp/product/…` (kể cả `/gp/aw/d/…`). Nếu ASIN đã thuộc máy khác trong mẻ, gửi tối đa một Back cho lần chọn đó, xác nhận về danh sách, cuộn tiếp rồi chọn lại. Giới hạn số lượt tìm; hết giới hạn thì dừng đúng máy.
4. Khi giữ chỗ ASIN thành công, cuộn chậm hai lượt trên trang chi tiết, xem thêm 4–5 giây sau lượt cuối. B9a hoàn tất tại trang sản phẩm. Lưu số lượt cuộn, dấu chạm/Back, mã ASIN và mốc chờ trong `RegistrationState` riêng máy; lỗi đọc/chạm không rõ đã gửi thì dừng, không gửi lặp mù.

## Giới hạn kiểm chứng

Chỉ kiểm thử bằng màn và ADB giả; chưa chứng minh 12 Swarmote thật chạy được hoặc phiên tool đang mở nạp mã mới. Không lưu URL chứa dữ liệu tài khoản hay ảnh màn cá nhân vào log/tài liệu. Không suy diễn các bước sau b9a.
