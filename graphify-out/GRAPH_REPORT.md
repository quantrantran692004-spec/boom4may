# Graph Report - bom4may  (2026-11-29)

## Corpus Check
- 146 files · ~195,170 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 2, .bat 1, .pyw 1)

## Summary
- 2555 nodes · 9060 edges · 110 communities (88 shown, 22 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 1308 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `fecdf8d0`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _scroll_up
- Q1FlowTests
- _create_profile_form
- BulkInputTests
- ProxyConfig
- open_adb_shell
- RunnerTests
- PostMenuStep
- web_reg_flow.py
- build_create_address_detail_steps
- 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ
- Danh mục từng bước đã biết — 13/11/2026
- StopResetTests
- CloudPhone
- amazon-android-tool
- Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ
- ._open_settings
- AttemptDeadline
- amazon_is_foreground
- phone_window_layout.py
- Điều hướng hai dạng menu ba gạch
- Q3Q4FlowTests
- change_us_flow.py
- phone_window_layout.py
- Nghiên cứu và tích hợp Swarmote
- marketplace_flow.py
- StatusCell
- core.py
- _account_icon_from_image
- subprocess
- PROJECT_INDEX.md
- RandomPrefixTests
- ui_backend.py
- otp.py
- profile_status
- _visible
- time
- _type_field
- build_create_address_steps
- main
- VisionFieldTests
- _read_nodes
- test_runner.py
- FakeControl
- desktop_theme.py
- Window
- ToolError
- test_isolated_reader.py
- cli.py
- parse_column
- b1–b11 Reliability and Latency Implementation Plan
- vision.py
- Danh mục ảnh nằm trong dự án
- ProfileRegistry
- Amazon Android Tool — Giai đoạn A/B
- start_device
- UiBackendTests
- cli.py
- Amazon trên Swarmote
- home_menu.py
- build_reload_payment_steps
- Bộ cài chia sẻ Windows x64
- CountryRecoveryTests
- resume_common_index
- VERIFICATION.md
- BatchDraft
- .test_single_row_paste_and_clear_touch_only_selected_failed_machine
- cloud_adb
- Proxy dự phòng trong RAM Implementation Plan
- PROJECT_HANDOFF.md
- .test_b10_stalled_whatsapp_pauses_only_affected_phone
- MachineCell
- ProfilesNavigationTests
- create_profile
- core.py
- build_post_auth_steps
- SafetyTests
- ._continue_profile
- _read_nodes_once
- swarmote_desktop.py
- _recognize
- CloudPhone
- OTP_DESIGN.md
- ExtendedRecoveryTests
- ._start_post_menu
- RegistrationState
- ProfileNotFound
- _proxy_postal_prefix
- parse_bulk_payload
- build_q1_steps
- GRAPH_AUDIT.md
- Window
- batch.py
- Giai đoạn 2 — bản thử State Machine riêng q7
- account_flow.py
- Bàn giao dừng theo yêu cầu người dùng — 13/11/2026
- 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật
- MenuReturnTests
- OTP_DESIGN.md
- ensure_manager_ready
- build_q5_steps
- _visual_form_button
- Q2FlowTests
- Luồng q1 từ menu ba gạch tới nhập OTP
- .test_b11_taps_otp_field_even_when_provider_read_fails
- PLAN.md
- Q5_FLOW.md

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 380 edges
2. `AttemptDeadline` - 243 edges
3. `CloudPhone` - 242 edges
4. `RunJob` - 189 edges
5. `RegistrationState` - 174 edges
6. `Window` - 125 edges
7. `build_common_steps()` - 116 edges
8. `PostMenuStep` - 105 edges
9. `PostMenuSession` - 96 edges
10. `Q1FlowTests` - 93 edges

## Surprising Connections (you probably didn't know these)
- `Cách xử lý ảnh tiếp theo` --references--> `screen()`  [INFERRED]
  FLOW_PROGRESS.md → amazon_android/account_flow.py
- `Bổ sung đọc ảnh OCR và chạm trực tiếp dự phòng cho b26 khi uiautomator dump WebView lỗi — 19/11/2026` --references--> `_read_hierarchy()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `b6 US +1 còn mở sau bốn cú chạm — 14/11/2026` --references--> `_wait_screen()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `q6 b1–b3a riêng, b4–b11 chung — 14/11/2026` --references--> `_ensure_menu()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `Điều tra q1/q2 mượt, q3+ lỗi thất thường khi chạy song song — 14/11/2026` --references--> `_ensure_menu()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py

## Import Cycles
- None detected.

## Communities (110 total, 22 thin omitted)

### Community 0 - "_scroll_up"
Cohesion: 0.29
Nodes (10): _scroll_up(), wait_until(), open_menu(), read_menu(), return_to_menu(), view(), visit(), action() (+2 more)

### Community 1 - "Q1FlowTests"
Cohesion: 0.07
Nodes (3): build_common_steps(), node(), Q1FlowTests

### Community 2 - "_create_profile_form"
Cohesion: 0.19
Nodes (9): _activate_manager(), _create_profile_form(), _invoke(), _profile_form_open(), _proxy_test_country(), _select_radio(), _unfiltered_single_page(), Đã có trong graph (+1 more)

### Community 4 - "ProxyConfig"
Cohesion: 0.18
Nodes (5): proxy_key(), ProxyReserve, ProxyConfig, proxy(), ProxyReserveTests

### Community 5 - "open_adb_shell"
Cohesion: 0.10
Nodes (20): _check_stop(), collapse_apps_panel(), collapse_terminal_panel(), open_adb_shell(), _pause(), _phone_window(), _progress_reporter(), report() (+12 more)

### Community 6 - "RunnerTests"
Cohesion: 0.08
Nodes (10): RunnerTests, create(), create(), failed_start(), run(), run(), failed(), run() (+2 more)

### Community 7 - "PostMenuStep"
Cohesion: 0.08
Nodes (17): PostMenuSession, at_create_b13(), pause_if_requested(), PostMenuStep, Công tắc dừng trước b13 của luồng Tạo, Công việc, PostMenuTests, first_step() (+9 more)

### Community 8 - "web_reg_flow.py"
Cohesion: 0.09
Nodes (39): _national_phone(), reconcile(), _CombinedStop, type_characters(), _account(), _box(), build_web_reg_steps(), b1() (+31 more)

### Community 9 - "build_create_address_detail_steps"
Cohesion: 0.12
Nodes (7): build_create_address_detail_steps(), AddressDetailTests, read(), adb(), tap(), read(), item()

### Community 10 - "002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ"
Cohesion: 0.11
Nodes (13): 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Điều kiện dừng, 004 — Làm giao diện phản ánh sự thật và đo tốc độ mẻ, Các bước (+5 more)

### Community 11 - "Danh mục từng bước đã biết — 13/11/2026"
Cohesion: 0.06
Nodes (35): Bản thử q7 State Machine — 14/11/2026, Chung b10 — Chuyển WhatsApp sang SMS, Chung b11 — Lấy và gõ OTP SMS, Chung b11a — Chạm ô OTP trên màn SMS, Chung b11b — Xác minh đăng nhập hoặc bấm Create của luồng tạo, Chung b12–b15 — Mở ba gạch rồi ba lượt điều hướng ngẫu nhiên, Chung b4 — Sign In từ menu, Chung b4a — Chạm ô SĐT (+27 more)

### Community 13 - "StopResetTests"
Cohesion: 0.07
Nodes (3): retry_preparation(), P03 — Mở form New Profile, StopResetTests

### Community 14 - "CloudPhone"
Cohesion: 0.11
Nodes (15): CloudPhone, package_path(), probe(), prop(), reported_installer(), route(), _confirm_menu_fallback(), _menu_evidence() (+7 more)

### Community 16 - "Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ"
Cohesion: 0.07
Nodes (29): 14 ảnh menu chung b1–b3 ngẫu nhiên — 14/11/2026, B16–b22 chung — Đổi marketplace sang United States (18/11/2026), B32–b39 — Reload Balance, thêm thẻ và địa chỉ thanh toán (21/11/2026), B6 — Hai ảnh đính kèm mới ngày 13/11/2026, Menu chung ảnh 01 — Danh sách chữ, Menu chung ảnh 02 — App Store bên phải sau khi Amazon mở, q1 b6 — US +1 hiện nhưng chạm không đóng hộp, 14/11/2026, q1 ảnh 01 — Menu và ba thẻ (+21 more)

### Community 17 - "._open_settings"
Cohesion: 0.12
Nodes (8): startup_geometry(), save(), Settings hiện chậm — 14/11/2026, DesktopLayoutTests, __init__(), descendants(), __init__(), __init__()

### Community 18 - "AttemptDeadline"
Cohesion: 0.06
Nodes (24): AttemptDeadline, ChangeUsFlowTests, node(), MarketplaceFlowTests, read(), adb(), read(), tap() (+16 more)

### Community 19 - "amazon_is_foreground"
Cohesion: 0.13
Nodes (6): amazon_is_foreground(), cloud_serials(), scan(), CloudBridgeTests, adb(), Ẩn cửa sổ cmd khi gọi ADB — 2026-11-13

### Community 20 - "phone_window_layout.py"
Cohesion: 0.14
Nodes (5): arrange_on_open(), _row_if_fits(), _sort_key(), _tiles(), PhoneWindowLayoutTests

### Community 21 - "Điều hướng hai dạng menu ba gạch"
Cohesion: 0.50
Nodes (4): Bằng chứng và phạm vi, Kiểm chứng, Quy tắc chạy, Điều hướng hai dạng menu ba gạch

### Community 22 - "Q3Q4FlowTests"
Cohesion: 0.23
Nodes (3): build_q3_steps(), build_q4_steps(), Q3Q4FlowTests

### Community 23 - "change_us_flow.py"
Cohesion: 0.11
Nodes (47): focus_otp(), focus_phone(), _button(), _field(), _form_action(), _tap_input(), _after_back(), _browse() (+39 more)

### Community 24 - "phone_window_layout.py"
Cohesion: 0.09
Nodes (18): ActionValidator, _already_reached_result(), _browse_ready_after_sms(), build_q7_pilot_steps(), run(), _past_known_step(), RecoveryHandler, ResultVerifier (+10 more)

### Community 25 - "Nghiên cứu và tích hợp Swarmote"
Cohesion: 0.40
Nodes (4): Hành vi có bằng chứng, Kiểm thử còn lại, Nghiên cứu và tích hợp Swarmote, Phần đã áp dụng

### Community 26 - "marketplace_flow.py"
Cohesion: 0.12
Nodes (31): _text(), _person(), _post_done_person(), _account_tab(), build_marketplace_steps(), run(), account_target(), back_and_read_text() (+23 more)

### Community 27 - "StatusCell"
Cohesion: 0.13
Nodes (3): StatusCell, TableText, Tooltip

### Community 28 - "core.py"
Cohesion: 0.19
Nodes (13): app_data_dir(), avd_names(), configure_avd(), create_avd(), doctor(), executable(), installed_image(), run() (+5 more)

### Community 30 - "subprocess"
Cohesion: 0.07
Nodes (20): main(), _first_point(), create_shortcut(), relaunch_command(), runtime(), set_process_identity(), set_window_identity(), main() (+12 more)

### Community 31 - "PROJECT_INDEX.md"
Cohesion: 0.23
Nodes (5): Bản đồ repository, Luồng q2 từ menu ba gạch, q3 — b1–b3 và nối luồng chung, q4 — Giỏ hàng, Pets, Home and DIY, q6 — Trang chủ, Giỏ hàng, menu và một thẻ

### Community 32 - "RandomPrefixTests"
Cohesion: 0.11
Nodes (4): RandomPrefixTests, adb(), adb(), adb()

### Community 33 - "ui_backend.py"
Cohesion: 0.29
Nodes (5): swarmote_adb_path(), swarmote_tunnel_owner(), _connect(), _failed(), _Session

### Community 34 - "otp.py"
Cohesion: 0.10
Nodes (9): browser_launch_options(), extract_otp(), _NoRedirect, read_otp(), _read_otp_in_browser(), validate_otp_url(), wait_for_new_otp(), OtpTests (+1 more)

### Community 35 - "profile_status"
Cohesion: 0.15
Nodes (16): ready_for_home_menu(), _descendants(), install_amazon(), check_stop(), _main_window(), collect(), _one(), _profile_checkbox() (+8 more)

### Community 36 - "_visible"
Cohesion: 0.13
Nodes (28): _bounds(), _visible(), _action(), _address_form(), _addresses(), _bounded_native(), run(), _default_box_target() (+20 more)

### Community 37 - "time"
Cohesion: 0.18
Nodes (12): require_online(), _field_for_label(), fill_identifier(), fill_signup_form(), _nodes(), open_entry(), status(), _tap() (+4 more)

### Community 38 - "_type_field"
Cohesion: 0.15
Nodes (5): _type_field(), _UiReadIncomplete, fail(), FlowRecoveryTests, form()

### Community 39 - "build_create_address_steps"
Cohesion: 0.24
Nodes (4): build_create_address_steps(), CreateAddressFlowTests, read(), node()

### Community 40 - "main"
Cohesion: 0.20
Nodes (8): main(), Đợt tăng tốc và tự phục hồi b4–b11 ngày 13/11/2026, File dự án mà Graphify không phân tích trực tiếp, .gitignore, Launch Swarmote Tool.pyw, pyproject.toml, Ảnh PNG trong dự án, LauncherTests

### Community 41 - "VisionFieldTests"
Cohesion: 0.21
Nodes (4): _input_box(), _single_input_border(), detection(), VisionFieldTests

### Community 42 - "_read_nodes"
Cohesion: 0.16
Nodes (25): _at_or_after(), country(), sign_in(), _country_nodes(), _CountryReadStop, _ensure_menu(), _find_scrolling(), menu_layout() (+17 more)

### Community 43 - "test_runner.py"
Cohesion: 0.15
Nodes (8): default_path(), load_settings(), save_settings(), settings_path(), ProfileCountryUnknown, ProfileCreateNotSubmitted, ProfileManagerWindowError, unavailable()

### Community 44 - "FakeControl"
Cohesion: 0.13
Nodes (5): ParallelInstallTests, PhoneWindow, FakeControl, InstallTests, descendants()

### Community 45 - "desktop_theme.py"
Cohesion: 0.18
Nodes (7): Button, Entry, FooterNote, HeaderWave, icon(), ui_font(), section_heading()

### Community 47 - "ToolError"
Cohesion: 0.12
Nodes (28): confirmed_login_otp_nodes(), continue_number(), enter_otp(), finish_auto(), finish_create(), finish_login(), name(), phone_number() (+20 more)

### Community 48 - "test_isolated_reader.py"
Cohesion: 0.24
Nodes (7): phone_reader(), PhoneReader, ReaderResponseError, fake_worker(), IsolationTests, duplicate(), production_worker_with_fake_android()

### Community 49 - "cli.py"
Cohesion: 0.22
Nodes (5): _same_country_position(), CountryRecoveryTests, read(), wait(), node()

### Community 51 - "b1–b11 Reliability and Latency Implementation Plan"
Cohesion: 0.18
Nodes (10): b1–b11 Reliability and Latency Implementation Plan, Completion Criteria, File Map, Global Constraints, Review Focus, Task 1: Measure current step latency and classify existing failures, Task 2: Define safe retry, reconcile, pause, and stop behavior, Task 3: Reduce redundant UI reads and unnecessary waits (+2 more)

### Community 52 - "vision.py"
Cohesion: 0.13
Nodes (9): _bounds(), _canonical_text(), _compact(), _field_contents(), _field_is_blank(), _join_wrapped_categories(), _normalize(), ocr_nodes() (+1 more)

### Community 53 - "Danh mục ảnh nằm trong dự án"
Cohesion: 0.18
Nodes (11): amazon_android/assets/icons/, amazon_android/assets/obsidian_prism.png, amazon_android/assets/swarmote_tool_square.png và swarmote_tool.ico, assets/ui_history/machine7_input_before.png, assets/ui_history/reset_check.png, assets/ui_history/ui-12.png, assets/ui_history/ui_palette_preview.png, assets/ui_history/ui-preview.png (+3 more)

### Community 54 - "ProfileRegistry"
Cohesion: 0.15
Nodes (6): ProfileRegistry, absent(), ProfileRegistryTests, resume(), resume(), automatic()

### Community 55 - "Amazon Android Tool — Giai đoạn A/B"
Cohesion: 0.29
Nodes (7): Amazon Android Tool — Giai đoạn A/B, Cài trên máy Windows mới, Dán nhiều proxy, Sử dụng, Trạng thái nghiệm thu, Yêu cầu, Điện thoại đám mây Swarmote

### Community 57 - "start_device"
Cohesion: 0.27
Nodes (19): adb(), available_memory_mb(), check_play(), connected_devices(), Device, device_avd_name(), device_resources(), emergency_stop() (+11 more)

### Community 58 - "UiBackendTests"
Cohesion: 0.18
Nodes (6): country_reverse_points(), country_scroll(), read_tree(), ready(), _session(), UiBackendTests

### Community 59 - "cli.py"
Cohesion: 0.20
Nodes (9): main(), parser(), report(), open_amazon(), foreground(), get_device(), print_json(), Store (+1 more)

### Community 60 - "Amazon trên Swarmote"
Cohesion: 0.33
Nodes (5): Amazon trên Swarmote, Người dùng và công việc, Nền tảng, Điều chưa xác minh, Định hướng ngôn ngữ nếu xây dựng lại — 23/11/2026

### Community 61 - "home_menu.py"
Cohesion: 0.08
Nodes (25): b6 Country US +1 — 14/11/2026, B6 cuộn quốc gia và chọn lại — 13/11/2026, Biên bản kiểm tra thực tế — 2026-11-12, Cài và đo UiAutomator2 theo phê duyệt mới — 13/11/2026, Cập nhật luồng mẻ trước đó — 2026-11-13, Dừng riêng một máy — 14/11/2026, Focus ô nhập b4–b11 — 14/11/2026, Ghim taskbar — 13/11/2026 (+17 more)

### Community 62 - "build_reload_payment_steps"
Cohesion: 0.12
Nodes (9): build_reload_payment_steps(), node(), ReloadPaymentTests, adb(), wait(), read(), read(), read() (+1 more)

### Community 63 - "Bộ cài chia sẻ Windows x64"
Cohesion: 0.50
Nodes (3): Bộ cài chia sẻ Windows x64, Dựng lại, Nguồn thành phần

### Community 64 - "CountryRecoveryTests"
Cohesion: 0.08
Nodes (14): animations_enabled(), SmoothScrollableFrame, Bố cục, Bố cục được áp dụng, Chữ và tiến độ, Giao diện vận hành, Hướng thị giác, Kiểm chứng và phạm vi (+6 more)

### Community 65 - "resume_common_index"
Cohesion: 0.16
Nodes (4): resume_common_index(), ResumeRegistrationStateTests, factory(), factory()

### Community 66 - "VERIFICATION.md"
Cohesion: 0.17
Nodes (10): Kết luận và tích hợp, Kết quả thực tế, So sánh bộ đọc trên q1 — 13/11/2026, Thành phần thiết bị, b1–b3 bắt buộc có ba cú bấm — 14/11/2026, b1–b3 ngẫu nhiên cho 12 máy — 14/11/2026, b1–b3 ngẫu nhiên trên 12 máy, không dùng OCR — 14/11/2026, b6 cuộn tới đáy rồi vuốt ngược — 14/11/2026 (+2 more)

### Community 68 - ".test_single_row_paste_and_clear_touch_only_selected_failed_machine"
Cohesion: 0.09
Nodes (19): _phone_preparation_lock(), _prepare_phone(), _prepare_phone_locked(), progress(), stop_here(), run_batch(), fill_slots(), manually_selected() (+11 more)

### Community 69 - "cloud_adb"
Cohesion: 0.08
Nodes (35): _country_full_row(), _keyboard_visible(), _parse_ui_nodes(), _read_hierarchy(), _read_login_sms_visual(), _tap(), b2(), cloud_adb() (+27 more)

### Community 70 - "Proxy dự phòng trong RAM Implementation Plan"
Cohesion: 0.17
Nodes (10): ProxyTestFailed, Global Constraints, Proxy dự phòng trong RAM Implementation Plan, Review Focus, Task 1: Pool và dán dự phòng, Task 2: Cấp phát và vòng đời mẻ, Task 3: Bố cục hẹp và xác minh, P05 — Test Proxy rồi Create (+2 more)

### Community 71 - "PROJECT_HANDOFF.md"
Cohesion: 0.12
Nodes (16): b1–b3 ngẫu nhiên cho q1–q12 — 14/11/2026, B4–b11 chạy đồng thời và OCR — 14/11/2026, b6 US +1 còn mở sau bốn cú chạm — 14/11/2026, Bản thử State Machine q7 và b1–b3 mở mục con — 14/11/2026, Bỏ thời hạn tổng sau menu — 14/11/2026, Bổ sung đọc ảnh OCR và chạm trực tiếp dự phòng cho b26 khi uiautomator dump WebView lỗi — 19/11/2026, Cơ chế chụp ảnh OCR quét chữ ấn luôn cho toàn bộ b26–b31 — 19/11/2026, Dán nhiều proxy cách nhau bằng dấu cách — 14/11/2026 (+8 more)

### Community 74 - "ProfilesNavigationTests"
Cohesion: 0.11
Nodes (10): _open_profiles(), visible_profile_names(), control(), ProfilesNavigationTests, descendants(), descendants(), invoke(), descendants() (+2 more)

### Community 75 - "create_profile"
Cohesion: 0.17
Nodes (8): create_profile(), Giới hạn và lựa chọn cần xác minh, Kế hoạch sửa luồng mẻ Swarmote, Kết luận đã xác minh, Quy trình đích, Thứ tự thực hiện, CreationWindowVisibilityTests, Ẩn cửa sổ quản lý khi tạo Profile — 2026-11-13

### Community 76 - "core.py"
Cohesion: 0.09
Nodes (8): lines(), _markdown_cell_text(), _proxy_rows(), _table_cells(), _url_from_cell(), validate_card(), _automatic_resume_slots(), apartment_type()

### Community 77 - "build_post_auth_steps"
Cohesion: 0.22
Nodes (9): Hướng dẫn khi tiếp tục dự án, build_post_auth_steps(), Nhận diện giao diện lúc chạy, Nhập liệu và lỗi, Quy tắc tự động hóa sau menu ba gạch, Trạng thái hiện tại của dự án, Từng máy độc lập, Chung b16–b22 — Tài khoản và marketplace United States (+1 more)

### Community 80 - "_read_nodes_once"
Cohesion: 0.19
Nodes (11): _read_nodes_once(), _read_visual_nodes(), _resume_address_payment_index(), _visible_edit_fields(), _account_content(), current(), _serve(), _read() (+3 more)

### Community 81 - "swarmote_desktop.py"
Cohesion: 0.11
Nodes (6): BatchStartTests, checkbox(), toggle(), descendants(), FakeBox, FakeButton

### Community 82 - "_recognize"
Cohesion: 0.21
Nodes (6): _engine(), _recognize(), check(), ParallelOcrTests, engine(), read()

### Community 83 - "CloudPhone"
Cohesion: 0.07
Nodes (11): _first_point(), RunJob, AppSettings, DesktopResumeTests, PreparationThreadsTests, run(), install(), Q5FlowTests (+3 more)

### Community 84 - "OTP_DESIGN.md"
Cohesion: 0.12
Nodes (15): set_tk_icon(), B6 danh sách quốc gia vẫn mở sau khi chọn — 13/11/2026, Bàn giao trạng thái dự án — 13/11/2026, Bản chính boom4may và bản dự phòng — 14/11/2026, Bộ cài offline chia sẻ — 14/11/2026, Cài đặt máy mới, Dừng riêng máy đang chọn — 14/11/2026, q3/q4 đã nối b1–b3 và thử đồng thời bốn luồng — 13/11/2026 (+7 more)

### Community 85 - "ExtendedRecoveryTests"
Cohesion: 0.16
Nodes (7): MenuReadUnavailable, budget(), ExtendedRecoveryTests, read(), read(), read(), menu()

### Community 87 - "RegistrationState"
Cohesion: 0.04
Nodes (20): RegistrationState, build_random_steps(), browse(), finish_view(), build_tail_steps(), _choose_tail_target(), _TailChoicesExhausted, B1–b3 xem menu ngẫu nhiên cho 12 máy — 14/11/2026 (+12 more)

### Community 88 - "ProfileNotFound"
Cohesion: 0.18
Nodes (6): _profile_row_status(), ProfileLookupError, ProfileNotFound, Thiết kế yêu cầu, lookup(), broken()

### Community 89 - "_proxy_postal_prefix"
Cohesion: 0.48
Nodes (3): _proxy_postal_prefix(), controls(), ProxyPostalPrefixTests

### Community 90 - "parse_bulk_payload"
Cohesion: 0.18
Nodes (3): BulkRecord, parse_bulk_payload(), Value

### Community 92 - "GRAPH_AUDIT.md"
Cohesion: 0.50
Nodes (3): Cách kiểm tra sau mỗi sửa đổi, Giới hạn đã xác nhận, Kiểm tra độ phủ Graphify — cập nhật 26/11/2026

### Community 93 - "Window"
Cohesion: 0.09
Nodes (10): Window, 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Thiết kế yêu cầu (+2 more)

### Community 94 - "batch.py"
Cohesion: 0.32
Nodes (5): BatchItem, parse_proxy_line(), prepare_five(), ready_for_registration(), BatchSafetyTests

### Community 95 - "Giai đoạn 2 — bản thử State Machine riêng q7"
Cohesion: 0.40
Nodes (5): Cách thử bản pilot cũ (không áp dụng cho factory hiện hành), Giai đoạn 2 — bản thử State Machine riêng q7, Giới hạn, Phạm vi và quan hệ với luồng cũ, Sơ đồ

### Community 97 - "Bàn giao dừng theo yêu cầu người dùng — 13/11/2026"
Cohesion: 0.25
Nodes (7): Bàn giao dừng theo yêu cầu người dùng — 13/11/2026, Bằng chứng trực tiếp đã có, Bối cảnh đã hoàn tất trước lỗi hiện tại, Cách tiếp tục, Kiểm chứng gần nhất, Lỗi chính chưa xử lý xong, Yêu cầu mới nhất

### Community 98 - "003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật"
Cohesion: 0.25
Nodes (8): 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Quy trình đích, Rủi ro và bảo trì, Điều kiện dừng

### Community 100 - "OTP_DESIGN.md"
Cohesion: 0.50
Nodes (3): Nối vào bước tạo tài khoản sau khi xác minh màn hình Amazon, Thiết kế OTP cho từng Profile, Đã chuẩn bị

### Community 101 - "ensure_manager_ready"
Cohesion: 0.32
Nodes (3): ensure_manager_ready(), _swarmote_exe(), ManagerStartupTests

### Community 102 - "build_q5_steps"
Cohesion: 0.40
Nodes (4): build_q5_steps(), Cách xử lý ảnh tiếp theo, Phần riêng từng máy, Tiến độ hướng dẫn bằng ảnh — cập nhật 13/11/2026

### Community 103 - "_visual_form_button"
Cohesion: 0.47
Nodes (4): _ActionNotResolved, _visual_form_button(), _yellow_form_button(), Dự phòng dùng chung khi chạy song song — 14/11/2026

## Knowledge Gaps
- **1 isolated node(s):** `amazon-android-tool`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 615 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `_scroll_up`, `Q1FlowTests`, `_create_profile_form`, `BulkInputTests`, `ProxyConfig`, `open_adb_shell`, `RunnerTests`, `PostMenuStep`, `web_reg_flow.py`, `build_create_address_detail_steps`, `002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ`, `unittest`, `StopResetTests`, `CloudPhone`, `AttemptDeadline`, `amazon_is_foreground`, `change_us_flow.py`, `phone_window_layout.py`, `marketplace_flow.py`, `core.py`, `RandomPrefixTests`, `ui_backend.py`, `otp.py`, `profile_status`, `_visible`, `time`, `_type_field`, `build_create_address_steps`, `_read_nodes`, `test_runner.py`, `Window`, `test_isolated_reader.py`, `cli.py`, `parse_column`, `vision.py`, `ProfileRegistry`, `start_device`, `UiBackendTests`, `cli.py`, `build_reload_payment_steps`, `resume_common_index`, `BatchDraft`, `.test_single_row_paste_and_clear_touch_only_selected_failed_machine`, `cloud_adb`, `.test_b10_stalled_whatsapp_pauses_only_affected_phone`, `ProfilesNavigationTests`, `create_profile`, `core.py`, `._continue_profile`, `_read_nodes_once`, `swarmote_desktop.py`, `_recognize`, `CloudPhone`, `ExtendedRecoveryTests`, `._start_post_menu`, `RegistrationState`, `ProfileNotFound`, `parse_bulk_payload`, `build_q1_steps`, `Window`, `batch.py`, `account_flow.py`, `ensure_manager_ready`, `_visual_form_button`, `.test_b11_taps_otp_field_even_when_provider_read_fails`?**
  _High betweenness centrality (0.370) - this node is a cross-community bridge._
- **Are the 66 inferred relationships involving `ToolError` (e.g. with `_read_nodes_once()` and `_resume_address_payment_index()`) actually correct?**
  _`ToolError` has 66 INFERRED edges - model-reasoned connections that need verification._
- **What connects `amazon-android-tool` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Q1FlowTests` be split into smaller, more focused modules?**
  _Cohesion score 0.06862745098039216 - nodes in this community are weakly interconnected._
- **Why does `Window` connect `Window` to `BulkInputTests`, `ProxyConfig`, `open_adb_shell`, `PostMenuStep`, `unittest`, `StopResetTests`, `CloudPhone`, `._open_settings`, `Q3Q4FlowTests`, `StatusCell`, `subprocess`, `RandomPrefixTests`, `desktop_theme.py`, `Window`, `ToolError`, `ProfileRegistry`, `start_device`, `CountryRecoveryTests`, `resume_common_index`, `BatchDraft`, `.test_single_row_paste_and_clear_touch_only_selected_failed_machine`, `Proxy dự phòng trong RAM Implementation Plan`, `MachineCell`, `core.py`, `._continue_profile`, `CloudPhone`, `OTP_DESIGN.md`, `._start_post_menu`, `RegistrationState`, `account_flow.py`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 59 inferred relationships involving `AttemptDeadline` (e.g. with `build_common_steps()` and `_country_full_row()`) actually correct?**
  _`AttemptDeadline` has 59 INFERRED edges - model-reasoned connections that need verification._
- **Should `BulkInputTests` be split into smaller, more focused modules?**
  _Cohesion score 0.11827956989247312 - nodes in this community are weakly interconnected._