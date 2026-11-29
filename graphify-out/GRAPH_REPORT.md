# Graph Report - bom4may  (2026-11-29)

## Corpus Check
- 146 files · ~194,066 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 2, .bat 1, .pyw 1)

## Summary
- 2543 nodes · 8996 edges · 97 communities (85 shown, 12 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 1304 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `2ba81e6c`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _scroll_up
- Q1FlowTests
- otp.py
- BulkInputTests
- ProxyConfig
- open_adb_shell
- RunnerTests
- PostMenuStep
- web_reg_flow.py
- build_create_address_detail_steps
- 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ
- Danh mục từng bước đã biết — 13/11/2026
- core.py
- StopResetTests
- CloudPhone
- amazon-android-tool
- Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ
- status_title
- AttemptDeadline
- amazon_is_foreground
- phone_window_layout.py
- MENU_ROUTING.md
- Q3Q4FlowTests
- _type_field
- phone_window_layout.py
- Nghiên cứu và tích hợp Swarmote
- marketplace_flow.py
- StatusCell
- core.py
- change_us_flow.py
- subprocess
- PROJECT_INDEX.md
- RandomPrefixTests
- ui_backend.py
- Swarmote V3 — đối chiếu ảnh mẫu 27/11/2026
- _choose_tail_target
- _visible
- time
- retry_preparation
- build_create_address_steps
- main
- .test_b10_stalled_whatsapp_pauses_only_affected_phone
- _read_nodes
- test_runner.py
- FakeControl
- desktop_theme.py
- Window
- route_list_menu
- PhoneReader
- cli.py
- bulk_input.py
- b1–b11 Reliability and Latency Implementation Plan
- desktop.py
- Danh mục ảnh nằm trong dự án
- ProfileRegistry
- Amazon Android Tool — Giai đoạn A/B
- Q2FlowTests
- start_device
- .test_tail_stop_after_swipe_resumes_remaining_view_before_back
- cli.py
- Amazon trên Swarmote
- home_menu.py
- build_reload_payment_steps
- Bộ cài chia sẻ Windows x64
- CountryRecoveryTests
- build_random_steps
- VERIFICATION.md
- BatchDraft
- .test_single_row_paste_and_clear_touch_only_selected_failed_machine
- .test_continue_respects_running_phones_from_same_batch
- Proxy dự phòng trong RAM Implementation Plan
- PROJECT_HANDOFF.md
- windows_identity.py
- MachineCell
- ProfilesNavigationTests
- Công tắc dừng trước b13 của luồng Tạo
- status_title
- build_post_auth_steps
- SafetyTests
- run
- account_flow.py
- swarmote_desktop.py
- PreparationProgressTests
- isolated_reader.py
- OTP_DESIGN.md
- .test_tail_child_waits_after_swipe_even_when_page_read_is_slow
- RegistrationState
- _proxy_postal_prefix
- test_shared_step_recovery.py
- Bàn giao dừng theo yêu cầu người dùng — 13/11/2026
- GRAPH_AUDIT.md
- ._apply_bulk_text
- Giai đoạn 2 — bản thử State Machine riêng q7
- cloud_adb
- on_worker
- MenuReturnTests
- OTP_DESIGN.md

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 379 edges
2. `CloudPhone` - 242 edges
3. `AttemptDeadline` - 239 edges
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

## Communities (97 total, 12 thin omitted)

### Community 0 - "_scroll_up"
Cohesion: 0.36
Nodes (9): _scroll_up(), open_menu(), read_menu(), return_to_menu(), view(), visit(), action(), visit_seconds() (+1 more)

### Community 1 - "Q1FlowTests"
Cohesion: 0.06
Nodes (4): build_common_steps(), node(), Q1FlowTests, provider_read()

### Community 2 - "otp.py"
Cohesion: 0.08
Nodes (13): ToolError, extract_otp(), _NoRedirect, read_otp(), _read_otp_in_browser(), validate_otp_url(), wait_for_new_otp(), _start_and_confirm() (+5 more)

### Community 3 - "BulkInputTests"
Cohesion: 0.06
Nodes (6): BulkRecord, parse_bulk_payload(), parse_column(), parse_records(), BulkInputTests, Value

### Community 4 - "ProxyConfig"
Cohesion: 0.18
Nodes (5): proxy_key(), ProxyReserve, ProxyConfig, proxy(), ProxyReserveTests

### Community 5 - "open_adb_shell"
Cohesion: 0.08
Nodes (26): package_path(), probe(), prop(), require_online(), ready_for_home_menu(), progress(), _check_stop(), collapse_apps_panel() (+18 more)

### Community 6 - "RunnerTests"
Cohesion: 0.08
Nodes (5): RunnerTests, failed_start(), run(), automatic(), delayed_start()

### Community 7 - "PostMenuStep"
Cohesion: 0.08
Nodes (12): PostMenuSession, at_create_b13(), pause_if_requested(), PostMenuStep, PostMenuTests, first_step(), reconcile(), step() (+4 more)

### Community 8 - "web_reg_flow.py"
Cohesion: 0.12
Nodes (34): reconcile(), type_characters(), _account(), _box(), build_web_reg_steps(), b1(), b2(), b3() (+26 more)

### Community 9 - "build_create_address_detail_steps"
Cohesion: 0.10
Nodes (9): build_create_address_detail_steps(), _new_prefix(), Tăng số lần thử đọc cây Android và bổ sung phương án dự phòng cho b23–b31 — 19/11/2026, AddressDetailTests, read(), adb(), tap(), read() (+1 more)

### Community 10 - "002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ"
Cohesion: 0.06
Nodes (27): emit(), 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ, Các bước, Kiểm tra bắt buộc, Phạm vi, Rủi ro và bảo trì, Điều kiện dừng, 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật (+19 more)

### Community 11 - "Danh mục từng bước đã biết — 13/11/2026"
Cohesion: 0.06
Nodes (36): B1–B3 hiện hành — Ba lượt ngẫu nhiên q1–q12, Bản thử q7 State Machine — 14/11/2026, Chung b10 — Chuyển WhatsApp sang SMS, Chung b11 — Lấy và gõ OTP SMS, Chung b11a — Chạm ô OTP trên màn SMS, Chung b11b — Xác minh đăng nhập hoặc bấm Create của luồng tạo, Chung b4 — Sign In từ menu, Chung b4a — Chạm ô SĐT (+28 more)

### Community 12 - "core.py"
Cohesion: 0.12
Nodes (5): open_amazon(), swarmote_tunnel_owner(), _automatic_resume_slots(), _confirm_menu_fallback(), _menu_evidence()

### Community 14 - "CloudPhone"
Cohesion: 0.09
Nodes (15): CloudPhone, MenuReadUnavailable, _nodes(), budget(), open_home_menu(), _tap(), read(), read() (+7 more)

### Community 16 - "Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ"
Cohesion: 0.07
Nodes (29): 14 ảnh menu chung b1–b3 ngẫu nhiên — 14/11/2026, B16–b22 chung — Đổi marketplace sang United States (18/11/2026), B32–b39 — Reload Balance, thêm thẻ và địa chỉ thanh toán (21/11/2026), B6 — Hai ảnh đính kèm mới ngày 13/11/2026, Menu chung ảnh 01 — Danh sách chữ, Menu chung ảnh 02 — App Store bên phải sau khi Amazon mở, q1 b6 — US +1 hiện nhưng chạm không đóng hộp, 14/11/2026, q1 ảnh 01 — Menu và ba thẻ (+21 more)

### Community 17 - "status_title"
Cohesion: 0.22
Nodes (6): status_title(), DesktopLayoutTests, __init__(), descendants(), __init__(), __init__()

### Community 18 - "AttemptDeadline"
Cohesion: 0.05
Nodes (25): AttemptDeadline, ChangeUsFlowTests, node(), MarketplaceFlowTests, read(), adb(), read(), tap() (+17 more)

### Community 19 - "amazon_is_foreground"
Cohesion: 0.14
Nodes (4): cloud_serials(), CloudBridgeTests, adb(), Ẩn cửa sổ cmd khi gọi ADB — 2026-11-13

### Community 20 - "phone_window_layout.py"
Cohesion: 0.14
Nodes (5): arrange_on_open(), _row_if_fits(), _sort_key(), _tiles(), PhoneWindowLayoutTests

### Community 21 - "MENU_ROUTING.md"
Cohesion: 0.23
Nodes (7): Bằng chứng và phạm vi, Kiểm chứng, Quy tắc chạy, Điều hướng hai dạng menu ba gạch, Luồng q1 từ menu ba gạch tới nhập OTP, Thử trên q1 đã có, Luồng q2 từ menu ba gạch

### Community 22 - "Q3Q4FlowTests"
Cohesion: 0.12
Nodes (5): build_q1_steps(), category(), build_q3_steps(), build_q4_steps(), Q3Q4FlowTests

### Community 23 - "_type_field"
Cohesion: 0.12
Nodes (49): confirmed_login_otp_nodes(), continue_number(), country(), finish_auto(), finish_create(), finish_login(), proceed(), send_sms() (+41 more)

### Community 24 - "phone_window_layout.py"
Cohesion: 0.09
Nodes (18): ActionValidator, _already_reached_result(), _browse_ready_after_sms(), build_q7_pilot_steps(), run(), _past_known_step(), RecoveryHandler, ResultVerifier (+10 more)

### Community 25 - "Nghiên cứu và tích hợp Swarmote"
Cohesion: 0.40
Nodes (4): Hành vi có bằng chứng, Kiểm thử còn lại, Nghiên cứu và tích hợp Swarmote, Phần đã áp dụng

### Community 26 - "marketplace_flow.py"
Cohesion: 0.21
Nodes (20): _browse(), b2(), _account_tab(), run(), account_target(), back_and_read_text(), foreground_ready(), recover_country_list() (+12 more)

### Community 27 - "StatusCell"
Cohesion: 0.13
Nodes (3): StatusCell, TableText, Tooltip

### Community 28 - "core.py"
Cohesion: 0.22
Nodes (12): app_data_dir(), avd_names(), create_avd(), doctor(), executable(), installed_image(), run(), sdk_root() (+4 more)

### Community 29 - "change_us_flow.py"
Cohesion: 0.20
Nodes (10): _account_icon_from_image(), _after_back(), b16(), _google_sheet(), _passkey_page(), _person(), _post_done_person(), _raw_nodes() (+2 more)

### Community 30 - "subprocess"
Cohesion: 0.16
Nodes (12): main(), check_runtime(), main(), verify(), _app_installed(), _app_paths(), _check_external_apps(), _install_python_dependencies() (+4 more)

### Community 31 - "PROJECT_INDEX.md"
Cohesion: 0.19
Nodes (5): Quy trình Swarmote hiện tại, Bản đồ repository, q3 — b1–b3 và nối luồng chung, q5 — ba thẻ riêng và b4–b11 chung, q6 — Trang chủ, Giỏ hàng, menu và một thẻ

### Community 32 - "RandomPrefixTests"
Cohesion: 0.11
Nodes (4): RandomPrefixTests, adb(), adb(), adb()

### Community 33 - "ui_backend.py"
Cohesion: 0.13
Nodes (11): swarmote_adb_path(), _connect(), country_reverse_points(), country_scroll(), _failed(), read_tree(), ready(), _session() (+3 more)

### Community 34 - "Swarmote V3 — đối chiếu ảnh mẫu 27/11/2026"
Cohesion: 0.17
Nodes (11): Bố cục, Bố cục được áp dụng, Chữ và tiến độ, Giao diện vận hành, Hướng thị giác, Kiểm chứng và phạm vi, Kích thước và cuộn, Phân tích màu ảnh mẫu (+3 more)

### Community 35 - "_choose_tail_target"
Cohesion: 0.25
Nodes (4): _choose_tail_target(), _TailChoicesExhausted, choose(), choose()

### Community 36 - "_visible"
Cohesion: 0.13
Nodes (34): _bounds(), _text(), _visible(), _menu_visible(), reported_installer(), _action(), _address_form(), _addresses() (+26 more)

### Community 37 - "time"
Cohesion: 0.19
Nodes (11): _field_for_label(), fill_identifier(), fill_signup_form(), _nodes(), open_entry(), status(), _tap(), _type_into() (+3 more)

### Community 38 - "retry_preparation"
Cohesion: 0.09
Nodes (16): enter_otp(), focus_otp(), focus_phone(), name(), phone_number(), read_sms_form(), _registration_nodes(), _ScreenWaitExpired (+8 more)

### Community 39 - "build_create_address_steps"
Cohesion: 0.24
Nodes (4): build_create_address_steps(), CreateAddressFlowTests, read(), node()

### Community 40 - "main"
Cohesion: 0.18
Nodes (9): main(), main(), Đợt tăng tốc và tự phục hồi b4–b11 ngày 13/11/2026, File dự án mà Graphify không phân tích trực tiếp, .gitignore, Launch Swarmote Tool.pyw, pyproject.toml, Ảnh PNG trong dự án (+1 more)

### Community 42 - "_read_nodes"
Cohesion: 0.10
Nodes (31): _at_or_after(), sign_in(), _country_nodes(), _CountryReadStop, _ensure_menu(), _find_scrolling(), home_visible(), menu_layout() (+23 more)

### Community 43 - "test_runner.py"
Cohesion: 0.14
Nodes (9): browser_launch_options(), default_path(), load_settings(), save_settings(), settings_path(), ProfileNotFound, Thiết kế yêu cầu, PackagedBrowserTests (+1 more)

### Community 44 - "FakeControl"
Cohesion: 0.13
Nodes (5): ParallelInstallTests, PhoneWindow, FakeControl, InstallTests, descendants()

### Community 45 - "desktop_theme.py"
Cohesion: 0.13
Nodes (9): Button, Entry, FooterNote, HeaderWave, icon(), startup_geometry(), state_style(), ui_font() (+1 more)

### Community 46 - "Window"
Cohesion: 0.08
Nodes (4): Window, otp_token(), Dán bảng Amazon có ghi chú thẻ live và URL OTP escaped — 14/11/2026, Trạng thái kiểm chứng và giới hạn

### Community 47 - "route_list_menu"
Cohesion: 0.25
Nodes (3): route_list_menu(), route(), Q6FlowTests

### Community 48 - "PhoneReader"
Cohesion: 0.24
Nodes (7): phone_reader(), PhoneReader, ReaderResponseError, fake_worker(), IsolationTests, duplicate(), production_worker_with_fake_android()

### Community 49 - "cli.py"
Cohesion: 0.27
Nodes (4): CountryRecoveryTests, read(), wait(), node()

### Community 50 - "bulk_input.py"
Cohesion: 0.12
Nodes (6): lines(), _markdown_cell_text(), _proxy_rows(), _table_cells(), _url_from_cell(), validate_card()

### Community 51 - "b1–b11 Reliability and Latency Implementation Plan"
Cohesion: 0.18
Nodes (10): b1–b11 Reliability and Latency Implementation Plan, Completion Criteria, File Map, Global Constraints, Review Focus, Task 1: Measure current step latency and classify existing failures, Task 2: Define safe retry, reconcile, pause, and stop behavior, Task 3: Reduce redundant UI reads and unnecessary waits (+2 more)

### Community 52 - "desktop.py"
Cohesion: 0.07
Nodes (19): _bounds(), _canonical_text(), _compact(), _engine(), _field_contents(), _field_is_blank(), _input_box(), _join_wrapped_categories() (+11 more)

### Community 53 - "Danh mục ảnh nằm trong dự án"
Cohesion: 0.18
Nodes (11): amazon_android/assets/icons/, amazon_android/assets/obsidian_prism.png, amazon_android/assets/swarmote_tool_square.png và swarmote_tool.ico, assets/ui_history/machine7_input_before.png, assets/ui_history/reset_check.png, assets/ui_history/ui-12.png, assets/ui_history/ui_palette_preview.png, assets/ui_history/ui-preview.png (+3 more)

### Community 54 - "ProfileRegistry"
Cohesion: 0.20
Nodes (5): ProfileRegistry, absent(), ProfileRegistryTests, lookup(), broken()

### Community 55 - "Amazon Android Tool — Giai đoạn A/B"
Cohesion: 0.29
Nodes (7): Amazon Android Tool — Giai đoạn A/B, Cài trên máy Windows mới, Dán nhiều proxy, Sử dụng, Trạng thái nghiệm thu, Yêu cầu, Điện thoại đám mây Swarmote

### Community 57 - "start_device"
Cohesion: 0.27
Nodes (19): adb(), available_memory_mb(), check_play(), configure_avd(), connected_devices(), Device, device_avd_name(), device_resources() (+11 more)

### Community 59 - "cli.py"
Cohesion: 0.16
Nodes (12): BatchItem, parse_proxy_line(), prepare_five(), main(), parser(), report(), scan(), get_device() (+4 more)

### Community 60 - "Amazon trên Swarmote"
Cohesion: 0.33
Nodes (5): Amazon trên Swarmote, Người dùng và công việc, Nền tảng, Điều chưa xác minh, Định hướng ngôn ngữ nếu xây dựng lại — 23/11/2026

### Community 61 - "home_menu.py"
Cohesion: 0.08
Nodes (24): b6 Country US +1 — 14/11/2026, B6 cuộn quốc gia và chọn lại — 13/11/2026, Biên bản kiểm tra thực tế — 2026-11-12, Cài và đo UiAutomator2 theo phê duyệt mới — 13/11/2026, Dừng riêng một máy — 14/11/2026, Focus ô nhập b4–b11 — 14/11/2026, Ghim taskbar — 13/11/2026, Giao diện sáng, dễ đọc — 2026-11-13 (+16 more)

### Community 62 - "build_reload_payment_steps"
Cohesion: 0.13
Nodes (9): build_reload_payment_steps(), node(), ReloadPaymentTests, adb(), wait(), read(), read(), read() (+1 more)

### Community 63 - "Bộ cài chia sẻ Windows x64"
Cohesion: 0.50
Nodes (3): Bộ cài chia sẻ Windows x64, Dựng lại, Nguồn thành phần

### Community 64 - "CountryRecoveryTests"
Cohesion: 0.12
Nodes (3): animations_enabled(), SmoothScrollableFrame, DesktopScrollTests

### Community 65 - "build_random_steps"
Cohesion: 0.08
Nodes (8): resume_common_index(), build_random_steps(), finish_view(), B1–b3 xem menu ngẫu nhiên cho 12 máy — 14/11/2026, adb(), adb(), adb(), adb()

### Community 66 - "VERIFICATION.md"
Cohesion: 0.13
Nodes (13): Kết luận và tích hợp, Kết quả thực tế, So sánh bộ đọc trên q1 — 13/11/2026, Thành phần thiết bị, b1–b3 bắt buộc có ba cú bấm — 14/11/2026, b1–b3 ngẫu nhiên cho 12 máy — 14/11/2026, b1–b3 ngẫu nhiên trên 12 máy, không dùng OCR — 14/11/2026, b6 cuộn tới đáy rồi vuốt ngược — 14/11/2026 (+5 more)

### Community 67 - "BatchDraft"
Cohesion: 0.20
Nodes (3): BatchDraft, Một quy luật để sửa mã về sau — 20/11/2026, BatchDraftTests

### Community 68 - ".test_single_row_paste_and_clear_touch_only_selected_failed_machine"
Cohesion: 0.16
Nodes (13): _phone_preparation_lock(), _prepare_phone(), _prepare_phone_locked(), stop_here(), run_batch(), fill_slots(), manually_selected(), refresh_slots() (+5 more)

### Community 70 - "Proxy dự phòng trong RAM Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Proxy dự phòng trong RAM Implementation Plan, Review Focus, Task 1: Pool và dán dự phòng, Task 2: Cấp phát và vòng đời mẻ, Task 3: Bố cục hẹp và xác minh

### Community 71 - "PROJECT_HANDOFF.md"
Cohesion: 0.10
Nodes (19): b1–b3 ngẫu nhiên cho q1–q12 — 14/11/2026, B4–b11 chạy đồng thời và OCR — 14/11/2026, b6 US +1 còn mở sau bốn cú chạm — 14/11/2026, Bản thử State Machine q7 và b1–b3 mở mục con — 14/11/2026, Bỏ thời hạn tổng sau menu — 14/11/2026, Bổ sung đọc ảnh OCR và chạm trực tiếp dự phòng cho b26 khi uiautomator dump WebView lỗi — 19/11/2026, Cơ chế chụp ảnh OCR quét chữ ấn luôn cho toàn bộ b26–b31 — 19/11/2026, File chính đã sửa (+11 more)

### Community 72 - "windows_identity.py"
Cohesion: 0.22
Nodes (6): create_shortcut(), relaunch_command(), runtime(), set_process_identity(), set_window_identity(), WindowsIdentityTests

### Community 74 - "ProfilesNavigationTests"
Cohesion: 0.08
Nodes (22): _activate_manager(), _create_profile_form(), _invoke(), _open_profiles(), ProfileCountryUnknown, ProfileCreateNotSubmitted, _proxy_test_country(), ProxyTestFailed (+14 more)

### Community 77 - "build_post_auth_steps"
Cohesion: 0.22
Nodes (9): Hướng dẫn khi tiếp tục dự án, build_post_auth_steps(), Nhận diện giao diện lúc chạy, Nhập liệu và lỗi, Quy tắc tự động hóa sau menu ba gạch, Trạng thái hiện tại của dự án, Từng máy độc lập, Chung b16–b22 — Tài khoản và marketplace United States (+1 more)

### Community 79 - "run"
Cohesion: 0.15
Nodes (5): create(), create(), run(), run(), run()

### Community 80 - "account_flow.py"
Cohesion: 0.09
Nodes (32): _ActionNotResolved, _keyboard_visible(), _parse_ui_nodes(), _read_hierarchy(), _read_login_sms_visual(), _read_nodes_once(), _read_visual_nodes(), _resume_address_payment_index() (+24 more)

### Community 81 - "swarmote_desktop.py"
Cohesion: 0.06
Nodes (29): _descendants(), inspect(), _main_window(), _one(), _profile_checkbox(), _profile_form_open(), _profile_row_status(), profile_status() (+21 more)

### Community 83 - "isolated_reader.py"
Cohesion: 0.11
Nodes (7): AccountData, retry_preparation(), RunJob, AppSettings, P03 — Mở form New Profile, DesktopResumeTests, SettingsTests

### Community 84 - "OTP_DESIGN.md"
Cohesion: 0.08
Nodes (18): save(), set_tk_icon(), B6 danh sách quốc gia vẫn mở sau khi chọn — 13/11/2026, Bàn giao trạng thái dự án — 13/11/2026, Bản chính boom4may và bản dự phòng — 14/11/2026, Bộ cài offline chia sẻ — 14/11/2026, Cài đặt máy mới, Dừng riêng máy đang chọn — 14/11/2026 (+10 more)

### Community 86 - ".test_tail_child_waits_after_swipe_even_when_page_read_is_slow"
Cohesion: 0.10
Nodes (4): browse(), read(), tap(), tap()

### Community 87 - "RegistrationState"
Cohesion: 0.10
Nodes (4): RegistrationState, build_tail_steps(), Q5FlowTests, RandomPrefixTests

### Community 89 - "_proxy_postal_prefix"
Cohesion: 0.48
Nodes (3): _proxy_postal_prefix(), controls(), ProxyPostalPrefixTests

### Community 90 - "test_shared_step_recovery.py"
Cohesion: 0.23
Nodes (5): SharedStepRecoveryTests, action(), action(), action(), action()

### Community 91 - "Bàn giao dừng theo yêu cầu người dùng — 13/11/2026"
Cohesion: 0.29
Nodes (6): Bàn giao dừng theo yêu cầu người dùng — 13/11/2026, Bối cảnh đã hoàn tất trước lỗi hiện tại, Cách tiếp tục, Kiểm chứng gần nhất, Lỗi chính chưa xử lý xong, Yêu cầu mới nhất

### Community 92 - "GRAPH_AUDIT.md"
Cohesion: 0.67
Nodes (3): Cách kiểm tra sau mỗi sửa đổi, Giới hạn đã xác nhận, Kiểm tra độ phủ Graphify — cập nhật 26/11/2026

### Community 93 - "._apply_bulk_text"
Cohesion: 0.13
Nodes (8): 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Thiết kế yêu cầu, Điều kiện dừng

### Community 95 - "Giai đoạn 2 — bản thử State Machine riêng q7"
Cohesion: 0.40
Nodes (5): Cách thử bản pilot cũ (không áp dụng cho factory hiện hành), Giai đoạn 2 — bản thử State Machine riêng q7, Giới hạn, Phạm vi và quan hệ với luồng cũ, Sơ đồ

### Community 96 - "cloud_adb"
Cohesion: 0.08
Nodes (32): _country_full_row(), scroll_view(), wait_until(), amazon_is_foreground(), cloud_adb(), foreground(), build_marketplace_steps(), RecoverableStepError (+24 more)

### Community 97 - "on_worker"
Cohesion: 0.10
Nodes (6): apartment_type(), PreparationThreadsTests, run(), install(), install(), on_worker()

### Community 100 - "OTP_DESIGN.md"
Cohesion: 0.50
Nodes (3): Nối vào bước tạo tài khoản sau khi xác minh màn hình Amazon, Thiết kế OTP cho từng Profile, Đã chuẩn bị

## Knowledge Gaps
- **1 isolated node(s):** `amazon-android-tool`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 613 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `otp.py` to `_scroll_up`, `Q1FlowTests`, `BulkInputTests`, `ProxyConfig`, `open_adb_shell`, `RunnerTests`, `PostMenuStep`, `web_reg_flow.py`, `build_create_address_detail_steps`, `core.py`, `StopResetTests`, `CloudPhone`, `AttemptDeadline`, `amazon_is_foreground`, `_type_field`, `phone_window_layout.py`, `marketplace_flow.py`, `core.py`, `change_us_flow.py`, `RandomPrefixTests`, `ui_backend.py`, `_choose_tail_target`, `_visible`, `time`, `retry_preparation`, `build_create_address_steps`, `_read_nodes`, `test_runner.py`, `Window`, `PhoneReader`, `cli.py`, `bulk_input.py`, `desktop.py`, `ProfileRegistry`, `start_device`, `cli.py`, `build_reload_payment_steps`, `build_random_steps`, `BatchDraft`, `.test_single_row_paste_and_clear_touch_only_selected_failed_machine`, `ProfilesNavigationTests`, `run`, `account_flow.py`, `swarmote_desktop.py`, `isolated_reader.py`, `RegistrationState`, `._apply_bulk_text`, `cloud_adb`, `on_worker`?**
  _High betweenness centrality (0.336) - this node is a cross-community bridge._
- **Are the 66 inferred relationships involving `ToolError` (e.g. with `_read_nodes_once()` and `_resume_address_payment_index()`) actually correct?**
  _`ToolError` has 66 INFERRED edges - model-reasoned connections that need verification._
- **What connects `amazon-android-tool` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Q1FlowTests` be split into smaller, more focused modules?**
  _Cohesion score 0.061175666438824335 - nodes in this community are weakly interconnected._
- **Why does `CloudPhone` connect `CloudPhone` to `_scroll_up`, `Q1FlowTests`, `otp.py`, `open_adb_shell`, `PostMenuStep`, `web_reg_flow.py`, `build_create_address_detail_steps`, `core.py`, `AttemptDeadline`, `amazon_is_foreground`, `Q3Q4FlowTests`, `_type_field`, `phone_window_layout.py`, `change_us_flow.py`, `RandomPrefixTests`, `ui_backend.py`, `_visible`, `time`, `retry_preparation`, `build_create_address_steps`, `_read_nodes`, `Window`, `route_list_menu`, `PhoneReader`, `cli.py`, `Q2FlowTests`, `cli.py`, `build_reload_payment_steps`, `build_random_steps`, `.test_single_row_paste_and_clear_touch_only_selected_failed_machine`, `build_post_auth_steps`, `account_flow.py`, `swarmote_desktop.py`, `isolated_reader.py`, `.test_tail_child_waits_after_swipe_even_when_page_read_is_slow`, `RegistrationState`, `cloud_adb`, `on_worker`, `MenuReturnTests`?**
  _High betweenness centrality (0.105) - this node is a cross-community bridge._
- **Are the 90 inferred relationships involving `CloudPhone` (e.g. with `build_common_steps()` and `_country_full_row()`) actually correct?**
  _`CloudPhone` has 90 INFERRED edges - model-reasoned connections that need verification._
- **Should `otp.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07729468599033816 - nodes in this community are weakly interconnected._