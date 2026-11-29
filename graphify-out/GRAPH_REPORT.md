# Graph Report - bom4may  (2026-11-29)

## Corpus Check
- 144 files · ~190,937 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 2, .bat 1, .pyw 1)

## Summary
- 2489 nodes · 8737 edges · 105 communities (80 shown, 25 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 1280 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `be480769`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- ToolError
- Q1FlowTests
- otp.py
- BulkInputTests
- ProxyConfig
- open_adb_shell
- RunnerTests
- PostMenuStep
- start_profile
- build_create_address_detail_steps
- 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ
- Danh mục từng bước đã biết — 13/11/2026
- StopResetTests
- CloudPhone
- amazon-android-tool
- Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ
- ._refresh_devices
- AttemptDeadline
- amazon_is_foreground
- phone_window_layout.py
- MENU_ROUTING.md
- Q3Q4FlowTests
- _type_field
- phone_window_layout.py
- Nghiên cứu và tích hợp Swarmote
- PostMenuStep
- StatusCell
- core.py
- home_menu.py
- PROJECT_INDEX.md
- RandomPrefixTests
- ui_backend.py
- build_common_steps
- _automatic_resume_slots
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
- ._continue_profile
- PhoneReader
- cli.py
- bulk_input.py
- b1–b11 Reliability and Latency Implementation Plan
- desktop.py
- Danh mục ảnh nằm trong dự án
- ProfileRegistry
- Amazon Android Tool — Giai đoạn A/B
- AppSettings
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
- parse_bulk_payload
- Proxy dự phòng trong RAM Implementation Plan
- PROJECT_HANDOFF.md
- windows_identity.py
- MachineCell
- ProfilesNavigationTests
- batch.py
- status_title
- build_post_auth_steps
- SafetyTests
- run
- account_flow.py
- swarmote_desktop.py
- ._open_settings
- isolated_reader.py
- OTP_DESIGN.md
- build_q1_steps
- .test_tail_child_waits_after_swipe_even_when_page_read_is_slow
- RegistrationState
- _nodes
- _proxy_postal_prefix
- test_shared_step_recovery.py
- Bàn giao dừng theo yêu cầu người dùng — 13/11/2026
- GRAPH_AUDIT.md
- 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng
- ._start_post_menu
- Giai đoạn 2 — bản thử State Machine riêng q7
- cloud_adb
- build_q5_steps
- MenuReturnTests
- OTP_DESIGN.md
- default_path
- Q5_FLOW.md
- CreationWindowVisibilityTests
- .test_b11_taps_otp_field_even_when_provider_read_fails

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 373 edges
2. `CloudPhone` - 238 edges
3. `AttemptDeadline` - 227 edges
4. `RunJob` - 181 edges
5. `RegistrationState` - 171 edges
6. `Window` - 123 edges
7. `build_common_steps()` - 116 edges
8. `PostMenuStep` - 100 edges
9. `PostMenuSession` - 93 edges
10. `Q1FlowTests` - 93 edges

## Surprising Connections (you probably didn't know these)
- `Bổ sung đọc ảnh OCR và chạm trực tiếp dự phòng cho b26 khi uiautomator dump WebView lỗi — 19/11/2026` --references--> `_read_hierarchy()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `b6 US +1 còn mở sau bốn cú chạm — 14/11/2026` --references--> `_wait_screen()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `q6 b1–b3a riêng, b4–b11 chung — 14/11/2026` --references--> `_ensure_menu()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `Điều tra q1/q2 mượt, q3+ lỗi thất thường khi chạy song song — 14/11/2026` --references--> `_ensure_menu()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `q5 b1–b3 riêng, b4–b11 chung — 14/11/2026` --references--> `build_common_steps()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py

## Import Cycles
- None detected.

## Communities (105 total, 25 thin omitted)

### Community 0 - "ToolError"
Cohesion: 0.10
Nodes (25): _keyboard_visible(), verify_menu_open(), scroll_view(), _raw_nodes(), ToolError, _read_text_region(), type_characters(), open_menu() (+17 more)

### Community 2 - "otp.py"
Cohesion: 0.10
Nodes (8): browser_launch_options(), extract_otp(), _NoRedirect, read_otp(), _read_otp_in_browser(), wait_for_new_otp(), OtpTests, PackagedBrowserTests

### Community 4 - "ProxyConfig"
Cohesion: 0.17
Nodes (7): proxy_key(), ProxyReserve, ProxyConfig, proxy(), ProxyReserveTests, create(), create()

### Community 5 - "open_adb_shell"
Cohesion: 0.09
Nodes (23): ready_for_home_menu(), _check_stop(), collapse_apps_panel(), ensure_manager_ready(), install_amazon(), check_stop(), collect(), open_adb_shell() (+15 more)

### Community 6 - "RunnerTests"
Cohesion: 0.08
Nodes (10): RunnerTests, create(), resume(), create(), failed_start(), resume(), failed(), automatic() (+2 more)

### Community 7 - "PostMenuStep"
Cohesion: 0.09
Nodes (10): PostMenuSession, at_create_b13(), pause_if_requested(), Công tắc dừng trước b13 của luồng Tạo, Công việc, PostMenuTests, first_step(), reconcile() (+2 more)

### Community 8 - "start_profile"
Cohesion: 0.11
Nodes (6): BatchStartTests, checkbox(), toggle(), descendants(), FakeBox, FakeButton

### Community 9 - "build_create_address_detail_steps"
Cohesion: 0.07
Nodes (18): build_create_address_detail_steps(), _new_prefix(), Tăng số lần thử đọc cây Android và bổ sung phương án dự phòng cho b23–b31 — 19/11/2026, _app_installed(), _app_paths(), _check_external_apps(), _install_python_dependencies(), main() (+10 more)

### Community 10 - "002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ"
Cohesion: 0.06
Nodes (26): 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Điều kiện dừng, 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật, Các bước (+18 more)

### Community 11 - "Danh mục từng bước đã biết — 13/11/2026"
Cohesion: 0.05
Nodes (37): Bản thử q7 State Machine — 14/11/2026, Chung b10 — Chuyển WhatsApp sang SMS, Chung b11 — Lấy và gõ OTP SMS, Chung b11a — Chạm ô OTP trên màn SMS, Chung b11b — Xác minh đăng nhập hoặc bấm Create của luồng tạo, Chung b12–b15 — Mở ba gạch rồi ba lượt điều hướng ngẫu nhiên, Chung b16–b22 — Tài khoản và marketplace United States, Chung b4 — Sign In từ menu (+29 more)

### Community 14 - "CloudPhone"
Cohesion: 0.10
Nodes (13): CloudPhone, route(), MenuReadUnavailable, _nodes(), budget(), open_home_menu(), _tap(), HomeMenuTests (+5 more)

### Community 16 - "Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ"
Cohesion: 0.07
Nodes (29): 14 ảnh menu chung b1–b3 ngẫu nhiên — 14/11/2026, B16–b22 chung — Đổi marketplace sang United States (18/11/2026), B32–b39 — Reload Balance, thêm thẻ và địa chỉ thanh toán (21/11/2026), B6 — Hai ảnh đính kèm mới ngày 13/11/2026, Menu chung ảnh 01 — Danh sách chữ, Menu chung ảnh 02 — App Store bên phải sau khi Amazon mở, q1 b6 — US +1 hiện nhưng chạm không đóng hộp, 14/11/2026, q1 ảnh 01 — Menu và ba thẻ (+21 more)

### Community 17 - "._refresh_devices"
Cohesion: 0.14
Nodes (4): startup_geometry(), state_style(), status_title(), DesktopLayoutTests

### Community 18 - "AttemptDeadline"
Cohesion: 0.05
Nodes (25): AttemptDeadline, ChangeUsFlowTests, node(), MarketplaceFlowTests, read(), adb(), read(), tap() (+17 more)

### Community 19 - "amazon_is_foreground"
Cohesion: 0.14
Nodes (5): amazon_is_foreground(), cloud_serials(), CloudBridgeTests, adb(), Ẩn cửa sổ cmd khi gọi ADB — 2026-11-13

### Community 20 - "phone_window_layout.py"
Cohesion: 0.14
Nodes (5): arrange_on_open(), _row_if_fits(), _sort_key(), _tiles(), PhoneWindowLayoutTests

### Community 21 - "MENU_ROUTING.md"
Cohesion: 0.27
Nodes (6): Bằng chứng và phạm vi, Kiểm chứng, Quy tắc chạy, Điều hướng hai dạng menu ba gạch, Luồng q1 từ menu ba gạch tới nhập OTP, Thử trên q1 đã có

### Community 22 - "Q3Q4FlowTests"
Cohesion: 0.21
Nodes (3): build_q3_steps(), build_q4_steps(), Q3Q4FlowTests

### Community 23 - "_type_field"
Cohesion: 0.10
Nodes (55): confirmed_login_otp_nodes(), focus_otp(), focus_phone(), read_sms_form(), _button(), _check_summary(), _field(), _form_action() (+47 more)

### Community 24 - "phone_window_layout.py"
Cohesion: 0.10
Nodes (16): ActionValidator, _already_reached_result(), build_q7_pilot_steps(), _past_known_step(), RecoveryHandler, ResultVerifier, StateDeadline, StateDetector (+8 more)

### Community 25 - "Nghiên cứu và tích hợp Swarmote"
Cohesion: 0.40
Nodes (4): Hành vi có bằng chứng, Kiểm thử còn lại, Nghiên cứu và tích hợp Swarmote, Phần đã áp dụng

### Community 26 - "PostMenuStep"
Cohesion: 0.15
Nodes (4): PostMenuStep, ResumeRegistrationStateTests, factory(), factory()

### Community 27 - "StatusCell"
Cohesion: 0.13
Nodes (3): StatusCell, TableText, Tooltip

### Community 28 - "core.py"
Cohesion: 0.14
Nodes (17): app_data_dir(), avd_names(), configure_avd(), create_avd(), doctor(), executable(), installed_image(), run() (+9 more)

### Community 30 - "home_menu.py"
Cohesion: 0.14
Nodes (9): open_amazon(), package_path(), probe(), prop(), reported_installer(), require_online(), main(), _confirm_menu_fallback() (+1 more)

### Community 31 - "PROJECT_INDEX.md"
Cohesion: 0.19
Nodes (6): Quy trình Swarmote hiện tại, Bản đồ repository, Luồng q2 từ menu ba gạch, q3 — b1–b3 và nối luồng chung, q4 — Giỏ hàng, Pets, Home and DIY, q6 — Trang chủ, Giỏ hàng, menu và một thẻ

### Community 32 - "RandomPrefixTests"
Cohesion: 0.11
Nodes (4): RandomPrefixTests, adb(), adb(), adb()

### Community 33 - "ui_backend.py"
Cohesion: 0.14
Nodes (11): swarmote_adb_path(), swarmote_tunnel_owner(), _connect(), country_reverse_points(), country_scroll(), _failed(), read_tree(), ready() (+3 more)

### Community 36 - "_visible"
Cohesion: 0.09
Nodes (55): _bounds(), _resume_address_payment_index(), _scroll_up(), _text(), _visible(), _menu_visible(), _action(), _address_form() (+47 more)

### Community 37 - "time"
Cohesion: 0.17
Nodes (12): reconcile(), _field_for_label(), fill_identifier(), fill_signup_form(), _nodes(), open_entry(), status(), _tap() (+4 more)

### Community 38 - "retry_preparation"
Cohesion: 0.14
Nodes (6): enter_otp(), _type_field(), _UiReadIncomplete, fail(), FlowRecoveryTests, form()

### Community 39 - "build_create_address_steps"
Cohesion: 0.24
Nodes (4): build_create_address_steps(), CreateAddressFlowTests, read(), node()

### Community 40 - "main"
Cohesion: 0.20
Nodes (8): main(), Đợt tăng tốc và tự phục hồi b4–b11 ngày 13/11/2026, File dự án mà Graphify không phân tích trực tiếp, .gitignore, Launch Swarmote Tool.pyw, pyproject.toml, Ảnh PNG trong dự án, LauncherTests

### Community 42 - "_read_nodes"
Cohesion: 0.09
Nodes (48): _at_or_after(), continue_number(), country(), finish_auto(), finish_create(), finish_login(), name(), phone_number() (+40 more)

### Community 43 - "test_runner.py"
Cohesion: 0.20
Nodes (5): ProfileLookupError, ProfileNotFound, Thiết kế yêu cầu, broken(), Nút New Profile trên Swarmote — 13/11/2026

### Community 44 - "FakeControl"
Cohesion: 0.13
Nodes (5): ParallelInstallTests, PhoneWindow, FakeControl, InstallTests, descendants()

### Community 45 - "desktop_theme.py"
Cohesion: 0.17
Nodes (7): Button, Entry, FooterNote, HeaderWave, icon(), ui_font(), section_heading()

### Community 46 - "Window"
Cohesion: 0.11
Nodes (3): Window, Các bước, PreparationProgressTests

### Community 48 - "PhoneReader"
Cohesion: 0.29
Nodes (6): phone_reader(), PhoneReader, fake_worker(), IsolationTests, duplicate(), production_worker_with_fake_android()

### Community 49 - "cli.py"
Cohesion: 0.27
Nodes (4): CountryRecoveryTests, read(), wait(), node()

### Community 50 - "bulk_input.py"
Cohesion: 0.11
Nodes (9): BulkRecord, lines(), _markdown_cell_text(), parse_column(), _proxy_rows(), _table_cells(), _url_from_cell(), validate_card() (+1 more)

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
Cohesion: 0.17
Nodes (4): ProfileRegistry, absent(), ProfileRegistryTests, lookup()

### Community 55 - "Amazon Android Tool — Giai đoạn A/B"
Cohesion: 0.29
Nodes (7): Amazon Android Tool — Giai đoạn A/B, Cài trên máy Windows mới, Dán nhiều proxy, Sử dụng, Trạng thái nghiệm thu, Yêu cầu, Điện thoại đám mây Swarmote

### Community 56 - "AppSettings"
Cohesion: 0.36
Nodes (6): save(), AppSettings, load_settings(), save_settings(), settings_path(), SettingsTests

### Community 57 - "start_device"
Cohesion: 0.27
Nodes (19): adb(), available_memory_mb(), check_play(), connected_devices(), Device, device_avd_name(), device_resources(), emergency_stop() (+11 more)

### Community 59 - "cli.py"
Cohesion: 0.22
Nodes (8): main(), parser(), report(), scan(), get_device(), print_json(), Store, inspect()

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
Cohesion: 0.07
Nodes (14): animations_enabled(), SmoothScrollableFrame, Bố cục, Bố cục được áp dụng, Chữ và tiến độ, Giao diện vận hành, Hướng thị giác, Kiểm chứng và phạm vi (+6 more)

### Community 65 - "build_random_steps"
Cohesion: 0.08
Nodes (8): resume_common_index(), build_random_steps(), finish_view(), B1–b3 xem menu ngẫu nhiên cho 12 máy — 14/11/2026, adb(), adb(), adb(), adb()

### Community 66 - "VERIFICATION.md"
Cohesion: 0.13
Nodes (13): Kết luận và tích hợp, Kết quả thực tế, So sánh bộ đọc trên q1 — 13/11/2026, Thành phần thiết bị, b1–b3 bắt buộc có ba cú bấm — 14/11/2026, b1–b3 ngẫu nhiên cho 12 máy — 14/11/2026, b1–b3 ngẫu nhiên trên 12 máy, không dùng OCR — 14/11/2026, b6 cuộn tới đáy rồi vuốt ngược — 14/11/2026 (+5 more)

### Community 68 - ".test_single_row_paste_and_clear_touch_only_selected_failed_machine"
Cohesion: 0.15
Nodes (14): _phone_preparation_lock(), _prepare_phone(), _prepare_phone_locked(), progress(), stop_here(), run_batch(), fill_slots(), manually_selected() (+6 more)

### Community 70 - "Proxy dự phòng trong RAM Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Proxy dự phòng trong RAM Implementation Plan, Review Focus, Task 1: Pool và dán dự phòng, Task 2: Cấp phát và vòng đời mẻ, Task 3: Bố cục hẹp và xác minh

### Community 71 - "PROJECT_HANDOFF.md"
Cohesion: 0.10
Nodes (19): b1–b3 ngẫu nhiên cho q1–q12 — 14/11/2026, B4–b11 chạy đồng thời và OCR — 14/11/2026, b6 US +1 còn mở sau bốn cú chạm — 14/11/2026, Bản thử State Machine q7 và b1–b3 mở mục con — 14/11/2026, Bỏ thời hạn tổng sau menu — 14/11/2026, Bổ sung đọc ảnh OCR và chạm trực tiếp dự phòng cho b26 khi uiautomator dump WebView lỗi — 19/11/2026, Cơ chế chụp ảnh OCR quét chữ ấn luôn cho toàn bộ b26–b31 — 19/11/2026, File chính đã sửa (+11 more)

### Community 72 - "windows_identity.py"
Cohesion: 0.18
Nodes (7): create_shortcut(), relaunch_command(), runtime(), set_process_identity(), set_window_identity(), apartment_type(), WindowsIdentityTests

### Community 74 - "ProfilesNavigationTests"
Cohesion: 0.13
Nodes (8): control(), ProfilesNavigationTests, descendants(), descendants(), invoke(), descendants(), descendants(), descendants()

### Community 75 - "batch.py"
Cohesion: 0.32
Nodes (5): BatchItem, parse_proxy_line(), prepare_five(), ready_for_registration(), BatchSafetyTests

### Community 77 - "build_post_auth_steps"
Cohesion: 0.22
Nodes (9): Hướng dẫn khi tiếp tục dự án, build_post_auth_steps(), Nhận diện giao diện lúc chạy, Nhập liệu và lỗi, Quy tắc tự động hóa sau menu ba gạch, Trạng thái hiện tại của dự án, Từng máy độc lập, b6 cuộn chạm đáy rồi vuốt ngược nhẹ tìm US +1 — 14/11/2026 (+1 more)

### Community 79 - "run"
Cohesion: 0.18
Nodes (4): run(), run(), run(), run()

### Community 80 - "account_flow.py"
Cohesion: 0.12
Nodes (16): _ActionNotResolved, _CountryReadStop, _parse_ui_nodes(), _read_login_sms_visual(), _read_nodes_once(), _read_visual_nodes(), _same_country_position(), _visible_edit_fields() (+8 more)

### Community 81 - "swarmote_desktop.py"
Cohesion: 0.09
Nodes (30): _activate_manager(), create_profile(), _create_profile_form(), _descendants(), _invoke(), _main_window(), _one(), _open_profiles() (+22 more)

### Community 82 - "._open_settings"
Cohesion: 0.18
Nodes (5): Settings hiện chậm — 14/11/2026, __init__(), descendants(), __init__(), __init__()

### Community 83 - "isolated_reader.py"
Cohesion: 0.07
Nodes (12): _first_point(), AccountData, retry_preparation(), RunJob, P03 — Mở form New Profile, DesktopResumeTests, PreparationThreadsTests, run() (+4 more)

### Community 84 - "OTP_DESIGN.md"
Cohesion: 0.12
Nodes (16): set_tk_icon(), B6 danh sách quốc gia vẫn mở sau khi chọn — 13/11/2026, Bàn giao trạng thái dự án — 13/11/2026, Bản chính boom4may và bản dự phòng — 14/11/2026, Bộ cài offline chia sẻ — 14/11/2026, Cài đặt máy mới, Dừng riêng máy đang chọn — 14/11/2026, Hàng đợi 4 máy với giới hạn 2 Running — 14/11/2026 (+8 more)

### Community 86 - ".test_tail_child_waits_after_swipe_even_when_page_read_is_slow"
Cohesion: 0.10
Nodes (4): browse(), read(), tap(), tap()

### Community 87 - "RegistrationState"
Cohesion: 0.09
Nodes (6): RegistrationState, build_tail_steps(), _choose_tail_target(), RandomPrefixTests, choose(), choose()

### Community 88 - "_nodes"
Cohesion: 0.16
Nodes (6): _start_and_confirm(), ExtendedRecoveryTests, read(), read(), read(), menu()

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

### Community 93 - "001 — Tách dữ liệu từng mẻ và đối chiếu số hàng"
Cohesion: 0.29
Nodes (7): 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Thiết kế yêu cầu, Điều kiện dừng

### Community 95 - "Giai đoạn 2 — bản thử State Machine riêng q7"
Cohesion: 0.40
Nodes (5): Cách thử bản pilot cũ (không áp dụng cho factory hiện hành), Giai đoạn 2 — bản thử State Machine riêng q7, Giới hạn, Phạm vi và quan hệ với luồng cũ, Sơ đồ

### Community 96 - "cloud_adb"
Cohesion: 0.08
Nodes (29): _country_full_row(), _read_hierarchy(), wait_until(), cloud_adb(), foreground(), RecoverableStepError, build_random_steps(), browse() (+21 more)

### Community 100 - "OTP_DESIGN.md"
Cohesion: 0.50
Nodes (3): Nối vào bước tạo tài khoản sau khi xác minh màn hình Amazon, Thiết kế OTP cho từng Profile, Đã chuẩn bị

## Knowledge Gaps
- **1 isolated node(s):** `amazon-android-tool`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 608 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `Q1FlowTests`, `otp.py`, `BulkInputTests`, `ProxyConfig`, `open_adb_shell`, `RunnerTests`, `PostMenuStep`, `start_profile`, `build_create_address_detail_steps`, `002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ`, `core.py`, `StopResetTests`, `CloudPhone`, `._refresh_devices`, `AttemptDeadline`, `amazon_is_foreground`, `_type_field`, `phone_window_layout.py`, `PostMenuStep`, `core.py`, `home_menu.py`, `RandomPrefixTests`, `ui_backend.py`, `build_common_steps`, `_visible`, `time`, `retry_preparation`, `build_create_address_steps`, `.test_b10_stalled_whatsapp_pauses_only_affected_phone`, `_read_nodes`, `test_runner.py`, `Window`, `._continue_profile`, `PhoneReader`, `cli.py`, `bulk_input.py`, `desktop.py`, `ProfileRegistry`, `AppSettings`, `start_device`, `cli.py`, `build_reload_payment_steps`, `build_random_steps`, `BatchDraft`, `.test_single_row_paste_and_clear_touch_only_selected_failed_machine`, `parse_bulk_payload`, `ProfilesNavigationTests`, `batch.py`, `account_flow.py`, `swarmote_desktop.py`, `isolated_reader.py`, `build_q1_steps`, `RegistrationState`, `_nodes`, `cloud_adb`, `default_path`, `CreationWindowVisibilityTests`, `.test_b11_taps_otp_field_even_when_provider_read_fails`?**
  _High betweenness centrality (0.369) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `ToolError` (e.g. with `_read_nodes_once()` and `_resume_address_payment_index()`) actually correct?**
  _`ToolError` has 63 INFERRED edges - model-reasoned connections that need verification._
- **What connects `amazon-android-tool` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `ToolError` be split into smaller, more focused modules?**
  _Cohesion score 0.10241820768136557 - nodes in this community are weakly interconnected._
- **Why does `Window` connect `Window` to `ToolError`, `BulkInputTests`, `ProxyConfig`, `open_adb_shell`, `PostMenuStep`, `core.py`, `StopResetTests`, `CloudPhone`, `._refresh_devices`, `Q3Q4FlowTests`, `PostMenuStep`, `StatusCell`, `home_menu.py`, `RandomPrefixTests`, `desktop_theme.py`, `._continue_profile`, `ProfileRegistry`, `AppSettings`, `start_device`, `CountryRecoveryTests`, `BatchDraft`, `Proxy dự phòng trong RAM Implementation Plan`, `MachineCell`, `._open_settings`, `isolated_reader.py`, `OTP_DESIGN.md`, `RegistrationState`, `001 — Tách dữ liệu từng mẻ và đối chiếu số hàng`, `._start_post_menu`?**
  _High betweenness centrality (0.101) - this node is a cross-community bridge._
- **Are the 89 inferred relationships involving `CloudPhone` (e.g. with `build_common_steps()` and `_country_full_row()`) actually correct?**
  _`CloudPhone` has 89 INFERRED edges - model-reasoned connections that need verification._
- **Should `Q1FlowTests` be split into smaller, more focused modules?**
  _Cohesion score 0.08181818181818182 - nodes in this community are weakly interconnected._