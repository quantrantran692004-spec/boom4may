# Amazon Android Tool — Giai đoạn A/B

Xem [PROJECT_INDEX.md](PROJECT_INDEX.md) để đi tới toàn bộ mã, tài liệu từng bước, ảnh hướng dẫn, kiểm chứng và cây Graphify.

## Dán nhiều proxy

Nhập mỗi proxy theo dạng `host:port:username:password`. Có thể dán nhiều proxy trên cùng một dòng, cách nhau bằng dấu cách hoặc xuống dòng. Khi mẻ chưa chạy, mỗi lần dán thêm sẽ điền vào các máy chưa có proxy: dán 7 proxy rồi 5 proxy sẽ gán Máy 1–7 rồi Máy 8–12. Dán lại danh sách tích lũy gồm đủ 12 proxy cũng chỉ thêm 5 proxy còn thiếu. Ô proxy của máy đang chọn nhận một proxy vào chính máy đó nếu còn trống; nếu máy đó đã có proxy, nó dùng máy trống kế tiếp. Khi cả 12 máy đã đầy, dán một proxy vào ô này sẽ sửa máy đang chọn. Các mục sau Máy 12 là proxy dự phòng. Chuỗi bốn trường hiện được dùng như SOCKS5; định dạng này không tự nhận biết HTTP/HTTPS từ nhà cung cấp.

Dòng **Proxy dự phòng** nhận riêng tối đa 100 proxy để chờ trong RAM, có thể dán bổ sung cả khi mẻ đang chạy. Dòng trống, ghi chú hoặc proxy sai dạng được bỏ qua; proxy hợp lệ vẫn được nhận. Khi Test Proxy báo thất bại hoặc Country không phải US hay Singapore trước khi tạo Profile, máy đó lấy proxy đầu danh sách, xóa khỏi danh sách dự phòng và Test lại. IP Singapore không cung cấp tiền tố mã bưu chính cho tìm địa chỉ US; bước địa chỉ dùng phương án dự phòng. Dòng này không gán proxy trước cho Máy 1–12; proxy dư từ dòng Proxy thông thường cũng vào cùng danh sách. Mẻ mới giữ các proxy chưa dùng, còn đóng ứng dụng sẽ xóa danh sách RAM. Lỗi sau khi Profile đã tạo không tự đổi proxy.

## Cài trên máy Windows mới

1. Cài Python 3.11 trở lên nếu máy chưa có.
2. Nhấp đúp `Install Swarmote Tool.bat`. Trình cài kiểm tra Chrome/Edge và Swarmote, hỏi trước khi mở trang tải nếu thiếu, tạo môi trường `.venv`, hỏi trước khi tải dependencies Python từ PyPI rồi mở giao diện.
3. Trong Swarmote, mở một Profile đang chạy và chọn **Terminal > ADB Shell** để tạo tunnel cho điện thoại.

Trình cài dùng một trong Chrome hoặc Edge để đọc OTP. Java và Android SDK chỉ cần cho các lệnh Android Emulator cục bộ, không cần cho chế độ Swarmote. Có thể chạy lại file `.bat` để kiểm tra hoặc sửa cài đặt. Nếu máy chưa có Python, file `.bat` sẽ đề nghị mở trang tải Python chính thức; cài Python xong thì chạy lại file đó.

Giao diện desktop nhận tối đa 12 Profile Swarmote mỗi mẻ. Sau khi tạo và xác nhận một Profile, tool gửi Start ngay nếu mẻ còn chỗ máy Running, rồi tiếp tục tạo Profile kế tiếp trong khi điện thoại trước đang cài Amazon. Mỗi điện thoại được mở Amazon và đưa tới menu ba gạch. Các lệnh Android Emulator cục bộ nằm ở phần dưới.

**Cấu hình trên máy đang dùng ngày 26/11/2026:** tối đa 2 máy Running tự động, không ẩn cửa sổ tạo Profile, chế độ Đăng nhập và sau đăng nhập chỉ thêm thẻ. Máy bấm **Tiếp tục** không chiếm slot tự động. `settings.json` được lưu tại `%LOCALAPPDATA%\AmazonAndroidTool\`, ngoài repository; trên máy mới chọn lại các giá trị này trong Settings nếu muốn cùng chế độ. Profile Swarmote, Device ID, proxy và dữ liệu mẻ đang chạy cũng không chuyển qua Git; nhập hoặc kết nối lại trên máy mới. Mã, ảnh, tài liệu và trình cài của dự án nằm trong repository.

Trong **Settings**, công tắc **Tạo tài khoản · dừng trước b13** mặc định tắt. Khi bật cho luồng Tạo thường, máy xác nhận tài khoản, hoàn tất b12 mở menu rồi tạm dừng trước cú bấm b13. Bấm **Tiếp tục** ở đúng máy để chạy từ b13; Đăng nhập và Đổi US từ đầu không dùng công tắc này. Giá trị công tắc được lưu trong `settings.json` cho lần mở ứng dụng sau.

Người dùng đã chọn hướng điện thoại đám mây Swarmote để tránh thời gian boot emulator cục bộ. Đã xác minh ADB và mở Amazon Shopping trên một Profile Swarmote thật; xem [VERIFICATION.md](VERIFICATION.md). Lệnh emulator ở phần dưới vẫn dành riêng cho Android Emulator cục bộ.

## Điện thoại đám mây Swarmote

Trong **Settings**, bật **MoreLogin Cloud Phone** rồi bấm **Lưu Settings** để kết nối MoreLogin ngay trong tool; tắt công tắc để dùng Swarmote. Thanh MoreLogin hiển thị số và tên máy, có **Làm mới** và ô token API tùy chọn. Nhánh MoreLogin nhận proxy từng hàng, tạo hoặc nhận lại Profile có proxy khớp, Start máy, cài/mở Amazon Shopping và nối bộ bước Android chung cho Tạo/Đăng nhập; nếu chưa có hàng Amazon thì chờ nhập. Các chế độ web không chạy trên MoreLogin. Giới hạn máy tự Start cùng lúc lấy từ Settings; máy Tiếp tục thủ công không chiếm slot tự động. Máy trả theo phút có thể phát sinh phí khi được Start. Kiểm tra proxy qua SOCKS5 và HTTPS, chưa bấm Network detection trong giao diện MoreLogin. Đã kiểm tra kết nối ADB, app đã cài và menu trên q1 thật; cài mới, tự Start và toàn bộ luồng tài khoản chưa thử thật. Khi mẻ đã có máy, giữ nguyên nền tảng đến mẻ mới để không trộn dữ liệu.

Mở giao diện bằng cách nhấp đúp `Launch Swarmote Tool.pyw` trong File Explorer. Khi `.venv` của dự án đã được cài, launcher dùng Python ở đó để nạp đúng dependencies, gồm OCR và UiAutomator2. Có thể chạy trực tiếp bằng `.venv\Scripts\pythonw.exe -m amazon_android.desktop`. Máy mới dùng `Install Swarmote Tool.bat` để kiểm tra và cài các thành phần còn thiếu.

Bộ đọc ưu tiên UiAutomator2 trên đúng serial ADB Swarmote. Lần kết nối đầu chép `u2.jar` vào thư mục tạm Android và khởi chạy bộ đọc, có thể chậm vài giây; các lần đọc sau dùng lại kết nối. Nếu không đọc được, tool dùng ADB/OCR dự phòng. Bàn phím Android giữ cách gõ từng ký tự bằng ADB.

Trên máy Windows khác, cài các thư viện từ thư mục dự án bằng `python -m pip install -e .` với Python 3.11 trở lên. Lệnh này cài cả Playwright. Máy cần có Chrome hoặc Edge. Tool đọc OTP trực tiếp bằng Chrome ẩn và thử Edge ẩn nếu Chrome không mở hoặc không đọc được trang. Sau đó mở tool bằng `python -m amazon_android.desktop` để dùng đúng môi trường vừa cài. Nhập URL OTP riêng cho từng máy trong mẻ mới.

Trong mục **Dán nhanh theo danh sách** có ba ô: **Proxy**, **Proxy dự phòng** và **Thông tin Amazon**. Dán proxy vào ô **Proxy** và bảng `SĐT | Mật khẩu | Tên | Thẻ | URL OTP` vào ô **Thông tin Amazon** bằng Ctrl+V hoặc nút **Dán clipboard**. Có thể dán 7 hàng rồi dán tiếp 5 hàng: mỗi nhóm vào các máy chưa có dữ liệu tương ứng; dán lại danh sách tích lũy sẽ cập nhật hàng chưa chạy khi nội dung thay đổi. Bảng Markdown có hàng gạch phân cách, cột trống và link URL dạng `[nhãn](URL)` đều được nhận; thẻ có dạng `số thẻ|tháng|năm`. Tool giữ SĐT, mật khẩu, tên, thẻ và URL OTP trên **cùng hàng**, kể cả khi bản sao có nhiều cột trống xen giữa. URL OTP nhận host HTTPS công khai có đường dẫn `/smsrecord?token=...`; mỗi máy cần URL riêng. Khi bấm Chạy, tool chỉ lấy máy đã đủ dữ liệu; máy còn trống có thể dán tiếp rồi bấm Chạy trong cùng mẻ. Máy đã chạy giữ dữ liệu của nó. Bảng phân bổ hiện đuôi thẻ và URL để kiểm tra; chọn hàng để xem URL đầy đủ. Thẻ được giữ trong bộ nhớ phiên và dùng ở b38 của nhánh Tạo khi tới form thêm thẻ.

Trong **Settings**, công tắc **2FA** mặc định tắt và chỉ dành cho luồng Tạo/Đăng nhập trên app; cấu hình được chốt riêng khi máy bắt đầu. Hàng Amazon có thể thêm khóa 2FA ngay sau URL OTP: `SĐT | Mật khẩu | Tên | Thẻ | URL OTP | 2FA`. Để trống nếu tài khoản chưa có; ô chi tiết của từng máy hiển thị khóa, có nút sao chép và hiện mã 6 số tự cập nhật. Dán lại cùng tài khoản mà không có 2FA sẽ giữ giá trị đã nhập trong bộ nhớ phiên. Khi bật công tắc, Đăng nhập có khóa dừng sau b11 nhập OTP SMS, trước b11b, để chờ hướng dẫn màn đăng nhập 2FA. Tạo và Đăng nhập chưa có khóa nối bộ bước bật chung: dùng mật khẩu cùng hàng, đọc khóa authenticator và nhập mã, chọn ô không yêu cầu OTP trên trình duyệt rồi bấm nút bật cuối. Khóa nhận được hiện ở máy tương ứng; kiểm thử luồng bật hiện là mô phỏng và OCR ảnh, chưa xác nhận trên Swarmote thật. Các luồng web và Đổi US từ đầu không áp dụng công tắc này.

Nếu Login & security yêu cầu xác minh SMS, tool lấy mã mới từ URL OTP cùng hàng, bỏ qua mã SMS trước đã biết rồi bấm Submit code. Nếu màn tự mở nhầm Your Orders, tool quay lại hình người và chọn Account. Khóa authenticator có thể được đọc từ QR khi chữ không rõ; khi đọc được cả hai, chúng phải khớp.

Sau thao tác bật 2FA, luồng đi qua hình người → ba gạch → Shop by Department → Books → See all deals, rồi dừng chờ hướng dẫn tiếp. Phần chọn sách chưa được triển khai.

Chỉ dán proxy cũng có thể chạy; bảng thông tin Amazon là tùy chọn. Sau một mẻ, bấm **Làm lại / mẻ mới** để nhập bộ 3, 5, 4… máy tiếp theo. Nút này xóa dữ liệu nhập trên giao diện nhưng không xóa Profile Swarmote. Mỗi mẻ dùng cố định Máy 1 = q1 đến Máy 12 = q12; trước khi tạo, tool xác nhận tên đó chưa tồn tại trong Swarmote. Nếu tên đã có, tool báo lỗi thay vì đổi sang q13, q14… hoặc dùng nhầm proxy cũ. Khi tên chưa có, tool đưa cửa sổ Swarmote lên trước, bấm **New Profile** và xác nhận form tạo đã mở rồi mới điền tên/proxy. Dữ liệu mẻ đang chạy bị khóa để không lệch với job đã gửi.

Nếu lỗi được xác định trước khi gửi Create, bấm **Chạy** để thử lại mẻ hiện tại mà không phải dán lại dữ liệu. Trong bảng, bấm **Lỗi · bấm xem** để đọc nguyên nhân từng máy. Nếu Create đã được gửi nhưng kết quả chưa chắc chắn, tool dừng để tránh tạo trùng. Đóng và mở lại tool sẽ bắt đầu phiên mới; dữ liệu mẻ cũ không được khôi phục.

Trong **Settings**, chọn tối đa 1–12 máy Running của mẻ; mặc định là 1 và lựa chọn được lưu cho những phiên sau. Ví dụ với 12 proxy và giới hạn 2, q1 được tạo rồi gửi Start, q2 được tạo trong lúc q1 khởi động/cài Amazon và cũng được Start. q3–q12 tiếp tục được tạo nhưng đợi chỗ trống. Khi bạn Stop một máy về trạng thái Offline trong Swarmote, tool tự mở Profile đang đợi đầu tiên; chỉ đóng cửa sổ điện thoại mà Profile vẫn Running sẽ không giải phóng chỗ. Tool không tự đóng máy đã mở. Bấm **Dừng** ở đúng hàng trong bảng phân bổ hoặc **Dừng Máy N** trong khung chi tiết để dừng tự động hóa của máy đó tại điểm an toàn; các máy khác và hàng đợi tiếp tục. Nút **Dừng cả mẻ** dừng toàn bộ. Máy đã dừng riêng có thể bấm **Tiếp tục** cùng hàng. Nếu máy còn đang chờ dừng an toàn, Tiếp tục nhận lệnh ngay và tự nối lại sau khi máy báo đã dừng. Dừng tự động hóa không tắt Profile Swarmote hoặc giải phóng slot Running. Các bước cài Amazon chạy song song trên các cửa sổ điện thoại, còn thao tác tạo Profile dùng cửa sổ quản lý Swarmote theo thứ tự. Profile có sẵn ngoài mẻ không được Start lại bởi mẻ mới. Công tắc **Đăng nhập Amazon** bật để dùng luồng đăng nhập; tắt để dùng luồng tạo tài khoản đang ổn định. Chế độ được lưu và gắn riêng cho từng máy khi bắt đầu luồng Amazon; đổi Settings không đổi luồng của máy đã chạy. Tiếp tục ở máy đã có Profile chạy lại ngay trên worker riêng; máy đã nối ADB vào ngay phiên sau menu, không chờ cuối lượt chuẩn bị của mẻ.

Giao diện giữ proxy, thông tin Amazon, thẻ, URL OTP và trạng thái mẻ trong bộ nhớ phiên, không ghi chúng vào SQLite/CSV. Bảng hiển thị trạng thái OTP ban đầu **Chưa yêu cầu mã**. Bộ đọc OTP tách sáu chữ số từ phản hồi `yes|Amazon: ... is your sign-in code.` sau khi bấm gửi SMS bằng trình duyệt ẩn. Cả 12 máy, gồm Máy 7, dùng ba lượt bấm danh mục/mục con ngẫu nhiên từ menu thật; b1/b2 chờ ít nhất 4 giây sau khi đọc trang mới rồi cuộn, xem thêm 4–6 giây; b3 xem 8–10 giây và không cuộn; nếu sang trang khác thì lượt tiếp mở lại ba gạch; b4–b11 dùng luồng chung với trạng thái riêng từng máy. Sau b11 và xác nhận OTP, b12 mở ba gạch; b13–b15 bấm điều hướng ngẫu nhiên đang hiện, không Trang chủ, không lặp trong máy và không trùng toàn chuỗi giữa các máy. Màn lag đọc lại ba lần. B13/b14 chờ trước cuộn 10 giây ở Tạo hoặc 3 giây ở Đăng nhập; b15 chờ 25 hoặc 6 giây; sau khi đọc trang chờ thêm 4 giây mới cuộn và xem thêm cùng khoảng thời gian tính từ cú cuộn trước khi Back. Sau b15 nối b16–b22 chung cho hai luồng: tab hình người → chờ đủ 10 giây → cờ/EN → Country/Region → cuộn tìm/chọn United States → Done → chờ tải rồi mở hình người. 7 ảnh ở `flow_images/shared/marketplace_us/`; sau b22, nhánh Tạo tiếp tục b23–b39 theo STEP_INVENTORY.md; nhánh Đăng nhập theo cấu hình riêng. Các file [Q1_FLOW.md](Q1_FLOW.md) đến [Q6_FLOW.md](Q6_FLOW.md) còn ghi chuỗi b1–b3 cố định cũ để tham chiếu. Không có thời hạn tổng b4–b11; màn chuyển chậm được đọc lại cho tới khi hiện hoặc người dùng bấm Dừng.

Menu thẻ và menu danh sách đều có ba lượt bấm/vuốt b1–b3 ngẫu nhiên theo kích thước Android của từng máy, không cần OCR. B1 của 12 máy được gán vị trí riêng trong mẻ. Nếu lệnh ADB lỗi, tool thử vị trí khác và tự lặp đúng bước; sau b3 chạm menu ba gạch rồi b4 Sign In dùng bộ nhận diện cũ. Xem [MENU_ROUTING.md](MENU_ROUTING.md) và [14 ảnh tham chiếu](IMAGE_EVIDENCE.md); đã qua test mô phỏng, chưa thử máy thật.

Nếu Profile q1–q12 đã được lưu ở mốc `MENU_OPEN` từ lượt trước, nút Tiếp tục sẽ nối lại ADB serial của máy đang Running rồi chạy b1 ngẫu nhiên của máy đó. Khi không có hàng Amazon, serial ADB hoặc máy đang Offline, hàng máy sẽ hiện lý do thay vì chỉ ghi đã tới menu.

Để thử **qN đã có sẵn**: Start máy tương ứng trong Swarmote và mở Amazon tới menu ba gạch; trong tool dán 1–12 hàng `SĐT | Mật khẩu | Tên | Thẻ | URL OTP` (có thể có cột trống trong bản sao), chọn Máy N rồi bấm **Thử qN từ menu ba gạch**. Các hàng khác vẫn hiển thị và giữ nguyên dữ liệu; q1–q12 dùng phiên riêng và có thể chạy song song; mỗi lần gắn kiểm tra một máy rồi khởi động worker riêng. Tool xác nhận đúng Profile đang Running và menu trên ADB serial của máy đó trước khi bắt đầu. Nút **Chạy máy trong mẻ** dành cho mẻ tạo Profile mới. Nếu bước nào lỗi, sửa trực tiếp trên máy đó rồi bấm **Tiếp tục** ở đúng hàng. Nút **Làm lại / mẻ mới** xóa dữ liệu và tiến độ trong tool, không xóa Profile Swarmote.

Khung điều phối sau menu có đồng hồ lượt riêng và nút **Tiếp tục** cho máy lỗi. Quy tắc gõ từng ký tự, dừng tại màn hình lỗi và chu kỳ thời hạn 3–4–5–4 phút được ghi trong [POST_MENU_REQUIREMENTS.md](POST_MENU_REQUIREMENTS.md). Kết quả sau nút Create chưa được xác nhận, nên trạng thái hoàn tất chỉ có nghĩa đã xong các bước được hướng dẫn.

Swarmote có "Batch Create" và "Batch Import" trên form tạo Profile. Bản tool này chưa dùng chúng: Batch Create yêu cầu proxy đã lưu trong Swarmote, còn kết quả/định dạng của Batch Import chưa được xác minh. Pha tạo Profile vẫn đi qua "Single Create" để Test proxy và xác nhận từng máy.

Bản Swarmote đang cài có ADB đi qua đường hầm SSH cục bộ khi mở `Terminal > ADB Shell` trong một Profile đang chạy. Công cụ dùng ADB mà Swarmote đóng gói, không đọc khóa SSH hoặc gọi API riêng của Swarmote.

```powershell
python -m amazon_android.cli cloud-scan
python -m amazon_android.cli cloud-open-amazon 127.0.0.1:PORT
python -m amazon_android.cli swarmote-inspect
python -m amazon_android.cli swarmote-create-profile --name "Amazon Test" --host proxy.example --port 12345 --username USER
python -m amazon_android.cli swarmote-status "Amazon Test"
python -m amazon_android.cli swarmote-start "Amazon Test"
python -m amazon_android.cli swarmote-adb-shell "Amazon Test"
python -m amazon_android.cli swarmote-install-amazon "Amazon Test"
python -m amazon_android.cli swarmote-ready "Amazon Test"
```

`cloud-scan` chỉ báo thiết bị ADB thật khi cổng local thuộc tiến trình Swarmote và kiểm tra package Amazon Shopping bằng Android Package Manager. `cloud-open-amazon` mở ứng dụng và xác nhận tiến trình/cửa sổ trước. Nếu ADB chưa có đường hầm, lệnh báo danh sách trống; không báo thành công dựa trên ảnh. Nguồn APK từ App Center Swarmote vẫn chưa xác minh là Google Play, dù Android có báo tên installer.

`swarmote-inspect` chỉ đọc cây UI Automation, không chiếm chuột. `swarmote-create-profile` điền proxy SOCKS5 trực tiếp trong biểu mẫu tạo một Profile Swarmote, hỏi mật khẩu proxy trong terminal. Nó dùng UIA Value/Invoke/Selection patterns, không gửi chuột hay bàn phím Windows. Nếu lệnh báo chưa xác định kết quả, phải chạy `swarmote-status` trước khi thử lại để tránh tạo trùng. `swarmote-ready` khởi chạy một Profile có sẵn, cài Amazon từ App Store Swarmote nếu thiếu, xác minh package qua ADB và đi tới ô nhập email/số điện thoại của Amazon. Chưa có lệnh gửi đăng ký tài khoản.

Lệnh CLI `swarmote-batch-five` là đường thử nghiệm cũ, chỉ nhận đúng 5 dòng và dừng ở màn đăng nhập Amazon. Nó chưa dùng registry qN hoặc trạng thái tiếp tục của giao diện desktop; hãy dùng giao diện cho các mẻ 1–12 máy. Lệnh CLI chưa được kiểm thử end-to-end trên 5 Profile thật.

ADB của Android SDK dùng server port 5038 để không khởi động lại ADB 36 của Swarmote trên cổng mặc định 5037.

## Yêu cầu

- Windows 10/11, Python 3.11+ và Java.
- Android SDK Command-line Tools, Platform Tools, Emulator và Google Play system image Android 35 x86_64.
- Google Play có thể yêu cầu người dùng đăng nhập và tự bấm cài Amazon Shopping.
- Nên có ít nhất 2.3 GB RAM trống cho thiết bị đầu và 3 GB trống trước khi bật thiết bị thứ hai. Chương trình từ chối khởi động nếu thiếu.

## Sử dụng

Từ PowerShell tại thư mục dự án:

```powershell
python -m amazon_android.cli doctor
python -m amazon_android.cli setup-sdk
python -m amazon_android.cli create-avd 1
python -m amazon_android.cli start 1
python -m amazon_android.cli status 1
python -m amazon_android.cli check-play 1
python -m amazon_android.cli install-amazon 1
python -m amazon_android.cli open-amazon 1
python -m amazon_android.cli stop 1
```

`setup-sdk` chỉ tải từ kho chính thức Google, kiểm checksum và yêu cầu xác nhận trong terminal trước khi tải/cài. Người dùng tự chấp nhận giấy phép SDK. Có thể cài SDK bằng Android Studio theo hướng dẫn chính thức rồi chạy `doctor`.

Thiết bị thứ hai: `create-avd 2`, sau đó `start 2 --allow-second`. Lệnh `devices`, `logs 1`, `test-report` cho thấy trạng thái và bằng chứng. Trạng thái SQLite nằm tại `%LOCALAPPDATA%\AmazonAndroidTool\state.sqlite3`. Không lưu mật khẩu hay OTP.

Nếu ADB bị treo, `emergency-stop 1` chỉ dừng tiến trình emulator khớp cả tên AVD và cổng đã cấu hình. `status 1` hiển thị CPU toàn máy, RAM trống và RAM tiến trình emulator.

Chỉ khi người dùng chủ động chấp nhận rủi ro thiếu RAM, `start 1 --force-low-memory` mới bỏ qua ngưỡng bộ nhớ cho lần chạy đó. Nhật ký ghi lại giá trị RAM lúc bắt đầu. Mặc định vẫn chặn khởi động khi thiếu RAM.

Lệnh `install-amazon` không tự xác nhận cài đặt trên Google Play. Nó chỉ báo thành công sau khi Android Package Manager trả về package và nguồn cài `com.android.vending`. Nếu bị hạn chế khu vực/tương thích, hết thời gian chờ sẽ báo lỗi. Lệnh `open-amazon` xác nhận riêng ứng dụng còn tiến trình và có cửa sổ được focus.

## Trạng thái nghiệm thu

Chạy `python -m amazon_android.cli test-report` trên máy đích. Chỉ TEST 01/02 được đánh giá tức thời từ ADB. Các phép thử khác giữ `NOT TESTED` cho tới khi có quy trình thực nghiệm riêng trên Android/Amazon thật.

