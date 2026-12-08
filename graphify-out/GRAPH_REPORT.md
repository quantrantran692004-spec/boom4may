# Graph Report - boom4may  (2026-12-07)

## Corpus Check
- 179 files · ~251,234 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 2, .bat 2, .pyw 1)

## Summary
- 3342 nodes · 12301 edges · 131 communities (98 shown, 33 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 1703 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b63900c3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- start_device
- FlowRecoveryTests
- marketplace_flow.py
- Window
- Proxy dự phòng trong RAM Implementation Plan
- build_change_us_steps
- RunnerTests
- AttemptDeadline
- otp.py
- AddressDetailTests
- create_profile
- Danh mục từng bước đã biết — 13/11/2026
- desktop.py
- StopResetTests
- screen
- amazon-android-tool
- Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ
- settings
- ProfileRegistry
- build_steps
- WebBrowseTests
- .test_only_confirmed_target_names_are_selected_for_one_start_command
- MarketplaceFlowTests
- UiBackendTests
- Nghiên cứu và tích hợp Swarmote
- CreateState
- change_us_flow.py
- AttemptDeadline
- .replace
- build_random_steps
- PROJECT_INDEX.md
- build_random_steps
- build_common_steps
- Bàn giao trạng thái dự án — 13/11/2026
- install_amazon
- _visible
- ._refresh_devices
- ProxyConfig
- BatchDraft
- SmoothScrollableFrame
- list_cloud_phones
- account_flow.py
- batch.py
- Q1FlowTests
- vision.py
- BulkInputTests
- ._build_main
- route_list_menu
- CountryRecoveryTests
- Q3Q4FlowTests
- b1–b11 Reliability and Latency Implementation Plan
- build_create_address_steps
- Danh mục ảnh nằm trong dự án
- MoreLoginRegistrationTests
- cli.py
- ui_backend.py
- prepare.py
- RunJob
- CloudBridgeTests
- Amazon trên Swarmote
- retry_preparation
- build_reload_payment_steps
- Bộ cài chia sẻ Windows x64
- IncrementalBatchTests
- q7_state_machine.py
- VERIFICATION.md
- open_home_menu
- 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng
- Swarmote V3 — đối chiếu ảnh mẫu 27/11/2026
- .test_b10_stalled_whatsapp_pauses_only_affected_phone
- parse_column
- SafetyTests
- ToolError
- ProfilesNavigationTests
- start_device
- build_web_reg_steps
- swarmote_desktop.py
- desktop.py
- Web Address b10–b17 Implementation Plan
- _read_hierarchy
- Amazon Android Tool — Giai đoạn A/B
- cloud_adb
- PROJECT_HANDOFF.md
- settings
- ._run
- File dự án mà Graphify không phân tích trực tiếp
- subprocess
- MachineCell
- ._start_post_menu
- Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy
- Biên bản kiểm tra thực tế — 2026-11-12
- Phone
- CloudPhone
- extract_valid_proxies
- two_fa_setup_flow.py
- prepare.py
- _proxy_postal_prefix
- Web browsing before Sign in Implementation Plan
- .test_missing_target_fallback_backs_then_uses_fresh_locale_text_on_all_modes_and_slots
- .__init__
- Web b9a Distinct Products Implementation Plan
- Giai đoạn 2 — bản thử State Machine riêng q7
- RegistrationState
- run_batch
- target
- _CombinedStop
- _ScreenWaitExpired
- .test_selected_stop_finishes_install_before_stopping_that_phone
- PhoneReader
- Tasks
- Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện
- Điều hướng hai dạng menu ba gạch
- Kiểm tra độ phủ Graphify — cập nhật 29/11/2026
- SharedFallbackTests
- .test_b11_taps_otp_field_even_when_provider_read_fails
- test_resume_state.py
- b9a
- _table_cells
- PostMenuStep
- OTP_DESIGN.md
- Luồng q1 từ menu ba gạch tới nhập OTP
- MenuReturnTests
- window.py
- Q5_FLOW.md

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 479 edges
2. `CloudPhone` - 354 edges
3. `AttemptDeadline` - 353 edges
4. `RegistrationState` - 295 edges
5. `RunJob` - 268 edges
6. `Window` - 163 edges
7. `PostMenuStep` - 142 edges
8. `PostMenuSession` - 132 edges
9. `build_common_steps()` - 127 edges
10. `AccountData` - 111 edges

## Surprising Connections (you probably didn't know these)
- `b6 US +1 còn mở sau bốn cú chạm — 14/11/2026` --references--> `_wait_screen()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `q6 b1–b3a riêng, b4–b11 chung — 14/11/2026` --references--> `_ensure_menu()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `Điều tra q1/q2 mượt, q3+ lỗi thất thường khi chạy song song — 14/11/2026` --references--> `_ensure_menu()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `q5 b1–b3 riêng, b4–b11 chung — 14/11/2026` --references--> `build_common_steps()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py
- `Tài liệu chi tiết` --references--> `build_common_steps()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py

## Import Cycles
- None detected.

## Communities (131 total, 33 thin omitted)

### Community 0 - "start_device"
Cohesion: 0.25
Nodes (12): app_data_dir(), avd_names(), create_avd(), doctor(), executable(), installed_image(), run(), sdk_root() (+4 more)

### Community 1 - "FlowRecoveryTests"
Cohesion: 0.12
Nodes (7): _clear_name_input(), _type_field(), _type_name_field(), type_characters(), Phục hồi khi ô nhập chưa nhận focus ở b4–b11 — 14/11/2026, FlowRecoveryTests, form()

### Community 2 - "marketplace_flow.py"
Cohesion: 0.13
Nodes (27): _account_icon_from_image(), _person(), _account_tab(), build_marketplace_steps(), run(), account_target(), back_and_read_text(), foreground_ready() (+19 more)

### Community 3 - "Window"
Cohesion: 0.09
Nodes (7): Button, Entry, icon(), ui_font(), Window, section_heading(), Các bước

### Community 4 - "Proxy dự phòng trong RAM Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Proxy dự phòng trong RAM Implementation Plan, Review Focus, Task 1: Pool và dán dự phòng, Task 2: Cấp phát và vòng đời mẻ, Task 3: Bố cục hẹp và xác minh

### Community 5 - "build_change_us_steps"
Cohesion: 0.12
Nodes (48): confirmed_login_otp_nodes(), _button(), _check_summary(), _field(), _form_action(), _national_phone(), _after_back(), _browse() (+40 more)

### Community 6 - "RunnerTests"
Cohesion: 0.06
Nodes (13): _manual_amazon_screen(), RunnerTests, create(), resume(), create(), failed_start(), run(), run() (+5 more)

### Community 7 - "AttemptDeadline"
Cohesion: 0.05
Nodes (21): route_list_menu(), reconcile(), route(), PostMenuSession, at_create_b13(), pause_if_requested(), Công tắc dừng trước b13 của luồng Tạo, Công việc (+13 more)

### Community 8 - "otp.py"
Cohesion: 0.10
Nodes (9): browser_launch_options(), extract_otp(), _NoRedirect, read_otp(), _read_otp_in_browser(), _same_otp_page(), wait_for_new_otp(), OtpTests (+1 more)

### Community 9 - "AddressDetailTests"
Cohesion: 0.10
Nodes (7): build_create_address_detail_steps(), AddressDetailTests, read(), adb(), tap(), read(), item()

### Community 10 - "create_profile"
Cohesion: 0.08
Nodes (20): 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Quy trình đích, Rủi ro và bảo trì, Điều kiện dừng (+12 more)

### Community 11 - "Danh mục từng bước đã biết — 13/11/2026"
Cohesion: 0.06
Nodes (35): B1–B3 hiện hành — Ba lượt ngẫu nhiên q1–q12, Bản thử q7 State Machine — 14/11/2026, Chung b10 — Chuyển WhatsApp sang SMS, Chung b11 — Lấy và gõ OTP SMS, Chung b11a — Chạm ô OTP trên màn SMS, Chung b11b — Xác minh đăng nhập hoặc bấm Create của luồng tạo, Chung b4 — Sign In từ menu, Chung b4a — Chạm ô SĐT (+27 more)

### Community 14 - "screen"
Cohesion: 0.09
Nodes (53): _at_or_after(), continue_number(), country(), enter_otp(), finish_auto(), finish_create(), finish_login(), focus_otp() (+45 more)

### Community 16 - "Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ"
Cohesion: 0.07
Nodes (29): 14 ảnh menu chung b1–b3 ngẫu nhiên — 14/11/2026, B16–b22 chung — Đổi marketplace sang United States (18/11/2026), B32–b39 — Reload Balance, thêm thẻ và địa chỉ thanh toán (21/11/2026), B6 — Hai ảnh đính kèm mới ngày 13/11/2026, Menu chung ảnh 01 — Danh sách chữ, Menu chung ảnh 02 — App Store bên phải sau khi Amazon mở, q1 b6 — US +1 hiện nhưng chạm không đóng hộp, 14/11/2026, q1 ảnh 01 — Menu và ba thẻ (+21 more)

### Community 17 - "settings"
Cohesion: 0.11
Nodes (8): read(), adb(), read(), tap(), read(), read(), read(), read()

### Community 18 - "ProfileRegistry"
Cohesion: 0.10
Nodes (12): ProfileRegistry, ProfileLookupError, ProfileNotFound, Thiết kế yêu cầu, absent(), ProfileRegistryTests, lookup(), broken() (+4 more)

### Community 19 - "build_steps"
Cohesion: 0.15
Nodes (5): build_steps(), MoreLoginTwoFATests, node(), node(), SwarmoteTwoFARecoveryTests

### Community 21 - ".test_only_confirmed_target_names_are_selected_for_one_start_command"
Cohesion: 0.09
Nodes (13): ProfileStartNotSubmitted, _select_profile_rows(), _selected_profile_names(), start_profile(), start_profiles_together(), _wait_for_selected(), delayed_start(), BatchStartTests (+5 more)

### Community 22 - "MarketplaceFlowTests"
Cohesion: 0.16
Nodes (5): MarketplaceFlowTests, pause(), read(), read(), node()

### Community 24 - "UiBackendTests"
Cohesion: 0.13
Nodes (10): _connect(), country_reverse_points(), country_scroll(), _failed(), read_tree(), ready(), _session(), _Session (+2 more)

### Community 25 - "Nghiên cứu và tích hợp Swarmote"
Cohesion: 0.40
Nodes (4): Hành vi có bằng chứng, Kiểm thử còn lại, Nghiên cứu và tích hợp Swarmote, Phần đã áp dụng

### Community 26 - "CreateState"
Cohesion: 0.22
Nodes (4): progress(), create_cloud_phone(), CreateState, MoreLoginCreateTests

### Community 27 - "change_us_flow.py"
Cohesion: 0.09
Nodes (5): resume_web_index(), AddressBrowser, WebAddressTests, timeout_after_back(), timeout_after_tap()

### Community 28 - "AttemptDeadline"
Cohesion: 0.13
Nodes (4): AttemptDeadline, ChangeUsFlowTests, pause(), node()

### Community 29 - ".replace"
Cohesion: 0.14
Nodes (3): waiting_morelogin(), otp_token(), validate_otp_url()

### Community 31 - "PROJECT_INDEX.md"
Cohesion: 0.19
Nodes (6): Quy trình Swarmote hiện tại, Bản đồ repository, Luồng q2 từ menu ba gạch, q3 — b1–b3 và nối luồng chung, q4 — Giỏ hàng, Pets, Home and DIY, q6 — Trang chủ, Giỏ hàng, menu và một thẻ

### Community 32 - "build_random_steps"
Cohesion: 0.11
Nodes (4): RandomPrefixTests, adb(), adb(), adb()

### Community 34 - "Bàn giao trạng thái dự án — 13/11/2026"
Cohesion: 0.12
Nodes (15): set_tk_icon(), B6 danh sách quốc gia vẫn mở sau khi chọn — 13/11/2026, Bàn giao trạng thái dự án — 13/11/2026, Bản chính boom4may và bản dự phòng — 14/11/2026, Bộ cài offline chia sẻ — 14/11/2026, Cài đặt máy mới, Dừng riêng máy đang chọn — 14/11/2026, q3/q4 đã nối b1–b3 và thử đồng thời bốn luồng — 13/11/2026 (+7 more)

### Community 35 - "install_amazon"
Cohesion: 0.13
Nodes (5): ParallelInstallTests, PhoneWindow, FakeControl, InstallTests, descendants()

### Community 36 - "_visible"
Cohesion: 0.10
Nodes (45): _bounds(), _keyboard_in_nodes(), _resume_address_payment_index(), _text(), _visible(), _menu_visible(), reported_installer(), configure_avd() (+37 more)

### Community 37 - "._refresh_devices"
Cohesion: 0.12
Nodes (4): state_style(), status_title(), run_batch_morelogin(), Mã hiện có

### Community 38 - "ProxyConfig"
Cohesion: 0.15
Nodes (7): proxy_key(), ProxyReserve, ProxyConfig, proxy(), ProxyReserveTests, create(), create()

### Community 41 - "list_cloud_phones"
Cohesion: 0.11
Nodes (12): worker(), list_cloud_phones(), MoreLoginError, check_socks5(), _matching_existing_phone(), _read_exact(), CloudWindow, worker() (+4 more)

### Community 42 - "account_flow.py"
Cohesion: 0.09
Nodes (25): _ActionNotResolved, _country_nodes(), _CountryReadStop, _morelogin_adb_online(), _MoreLoginContinuePending, _MoreLoginReadStop, _parse_ui_nodes(), _read_hierarchy() (+17 more)

### Community 43 - "batch.py"
Cohesion: 0.18
Nodes (7): BatchItem, parse_proxy_line(), prepare_five(), create_profile(), ready_for_registration(), BatchSafetyTests, CreationWindowVisibilityTests

### Community 45 - "vision.py"
Cohesion: 0.06
Nodes (22): _bounds(), _canonical_text(), _compact(), _engine(), _field_contents(), _field_is_blank(), _input_box(), _join_wrapped_categories() (+14 more)

### Community 47 - "._build_main"
Cohesion: 0.07
Nodes (7): animations_enabled(), FooterNote, HeaderWave, startup_geometry(), StatusCell, TableText, Tooltip

### Community 48 - "route_list_menu"
Cohesion: 0.12
Nodes (7): WebLoginFlowTests, amazon_home(), name_page(), node(), otp_page(), phone_page(), WebRegFlowTests

### Community 49 - "CountryRecoveryTests"
Cohesion: 0.27
Nodes (4): CountryRecoveryTests, read(), wait(), node()

### Community 50 - "Q3Q4FlowTests"
Cohesion: 0.10
Nodes (7): category_action(), build_q1_steps(), build_q3_steps(), build_q4_steps(), build_q5_steps(), Q3Q4FlowTests, Q6FlowTests

### Community 51 - "b1–b11 Reliability and Latency Implementation Plan"
Cohesion: 0.18
Nodes (10): b1–b11 Reliability and Latency Implementation Plan, Completion Criteria, File Map, Global Constraints, Review Focus, Task 1: Measure current step latency and classify existing failures, Task 2: Define safe retry, reconcile, pause, and stop behavior, Task 3: Reduce redundant UI reads and unnecessary waits (+2 more)

### Community 52 - "build_create_address_steps"
Cohesion: 0.26
Nodes (4): build_create_address_steps(), CreateAddressFlowTests, read(), node()

### Community 53 - "Danh mục ảnh nằm trong dự án"
Cohesion: 0.18
Nodes (11): amazon_android/assets/icons/, amazon_android/assets/obsidian_prism.png, amazon_android/assets/swarmote_tool_square.png và swarmote_tool.ico, assets/ui_history/machine7_input_before.png, assets/ui_history/reset_check.png, assets/ui_history/ui-12.png, assets/ui_history/ui_palette_preview.png, assets/ui_history/ui-preview.png (+3 more)

### Community 55 - "cli.py"
Cohesion: 0.26
Nodes (7): main(), parser(), report(), get_device(), print_json(), Store, read()

### Community 56 - "ui_backend.py"
Cohesion: 0.12
Nodes (7): arrange_on_open(), _row_if_fits(), _sort_key(), _tiles(), Hàng đợi 4 máy với giới hạn 2 Running — 14/11/2026, P06 — Start điện thoại và chờ slot, PhoneWindowLayoutTests

### Community 57 - "prepare.py"
Cohesion: 0.15
Nodes (5): MenuReadUnavailable, _nodes(), budget(), _notification_allow_button(), HomeMenuTests

### Community 58 - "RunJob"
Cohesion: 0.05
Nodes (19): Hướng dẫn khi tiếp tục dự án, build_post_auth_steps(), AccountData, RunJob, Nhận diện giao diện lúc chạy, Nhập liệu và lỗi, Quy tắc tự động hóa sau menu ba gạch, Trạng thái hiện tại của dự án (+11 more)

### Community 59 - "CloudBridgeTests"
Cohesion: 0.11
Nodes (11): cloud_serials(), open_amazon(), foreground(), package_path(), probe(), prop(), scan(), swarmote_tunnel_owner() (+3 more)

### Community 60 - "Amazon trên Swarmote"
Cohesion: 0.33
Nodes (5): Amazon trên Swarmote, Người dùng và công việc, Nền tảng, Điều chưa xác minh, Định hướng ngôn ngữ nếu xây dựng lại — 23/11/2026

### Community 61 - "retry_preparation"
Cohesion: 0.17
Nodes (3): emit(), retry_preparation(), P03 — Mở form New Profile

### Community 62 - "build_reload_payment_steps"
Cohesion: 0.10
Nodes (14): build_reload_payment_steps(), node(), ReloadPaymentTests, adb(), wait(), read(), read(), read() (+6 more)

### Community 63 - "Bộ cài chia sẻ Windows x64"
Cohesion: 0.50
Nodes (3): Dựng lại, Nguồn thành phần, ZIP chạy độc lập trên Windows x64

### Community 65 - "q7_state_machine.py"
Cohesion: 0.09
Nodes (16): ActionValidator, _already_reached_result(), build_q7_pilot_steps(), run(), _past_known_step(), ResultVerifier, StateDeadline, StateDetector (+8 more)

### Community 66 - "VERIFICATION.md"
Cohesion: 0.17
Nodes (10): Kết luận và tích hợp, Kết quả thực tế, So sánh bộ đọc trên q1 — 13/11/2026, Thành phần thiết bị, b1–b3 bắt buộc có ba cú bấm — 14/11/2026, b1–b3 ngẫu nhiên cho 12 máy — 14/11/2026, b1–b3 ngẫu nhiên trên 12 máy, không dùng OCR — 14/11/2026, b6 cuộn tới đáy rồi vuốt ngược — 14/11/2026 (+2 more)

### Community 67 - "open_home_menu"
Cohesion: 0.21
Nodes (6): _confirm_menu_fallback(), _menu_evidence(), open_home_menu(), ParallelNavigationRegressionTests, Cập nhật luồng mẻ trước đó — 2026-11-13, q14 mở Amazon lần đầu — 2026-11-13

### Community 68 - "001 — Tách dữ liệu từng mẻ và đối chiếu số hàng"
Cohesion: 0.29
Nodes (7): 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Thiết kế yêu cầu, Điều kiện dừng

### Community 69 - "Swarmote V3 — đối chiếu ảnh mẫu 27/11/2026"
Cohesion: 0.17
Nodes (11): Bố cục, Bố cục được áp dụng, Chữ và tiến độ, Giao diện vận hành, Hướng thị giác, Kiểm chứng và phạm vi, Kích thước và cuộn, Phân tích màu ảnh mẫu (+3 more)

### Community 73 - "ToolError"
Cohesion: 0.18
Nodes (12): require_online(), _field_for_label(), fill_identifier(), fill_signup_form(), _nodes(), open_entry(), status(), _tap() (+4 more)

### Community 74 - "ProfilesNavigationTests"
Cohesion: 0.08
Nodes (13): control(), ProfilesNavigationTests, descendants(), descendants(), invoke(), descendants(), descendants(), descendants() (+5 more)

### Community 75 - "start_device"
Cohesion: 0.30
Nodes (18): adb(), available_memory_mb(), check_play(), connected_devices(), Device, device_avd_name(), device_resources(), emergency_stop() (+10 more)

### Community 76 - "build_web_reg_steps"
Cohesion: 0.16
Nodes (32): _same_name(), _new_prefix(), _account(), build_web_reg_steps(), b1(), b10(), b14(), b15() (+24 more)

### Community 77 - "swarmote_desktop.py"
Cohesion: 0.05
Nodes (55): ready_for_home_menu(), _activate_manager(), _check_stop(), close_prior_profile_form(), _close_prior_profile_form(), collapse_apps_panel(), collapse_terminal_panel(), _create_profile_form() (+47 more)

### Community 78 - "desktop.py"
Cohesion: 0.09
Nodes (7): _automatic_resume_slots(), PreparationProgressTests, apartment_type(), PreparationThreadsTests, run(), install(), on_worker()

### Community 79 - "Web Address b10–b17 Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Review Focus, Task 1: Selector và trạng thái Browser địa chỉ, Task 2: Nối bước và Tiếp tục, Task 3: Bàn giao và kiểm tra, Web Address b10–b17 Implementation Plan

### Community 80 - "_read_hierarchy"
Cohesion: 0.19
Nodes (5): ExtendedRecoveryTests, read(), read(), read(), menu()

### Community 81 - "Amazon Android Tool — Giai đoạn A/B"
Cohesion: 0.29
Nodes (7): Amazon Android Tool — Giai đoạn A/B, Cài trên máy Windows mới, Dán nhiều proxy, Sử dụng, Trạng thái nghiệm thu, Yêu cầu, Điện thoại đám mây Swarmote

### Community 82 - "cloud_adb"
Cohesion: 0.05
Nodes (50): _country_full_row(), _keyboard_visible(), _scroll_up(), _tap(), scroll_view(), wait_until(), b2(), amazon_is_foreground() (+42 more)

### Community 83 - "PROJECT_HANDOFF.md"
Cohesion: 0.12
Nodes (16): b1–b3 ngẫu nhiên cho q1–q12 — 14/11/2026, B4–b11 chạy đồng thời và OCR — 14/11/2026, b6 US +1 còn mở sau bốn cú chạm — 14/11/2026, Bản thử State Machine q7 và b1–b3 mở mục con — 14/11/2026, Bỏ thời hạn tổng sau menu — 14/11/2026, Bổ sung đọc ảnh OCR và chạm trực tiếp dự phòng cho b26 khi uiautomator dump WebView lỗi — 19/11/2026, Cơ chế chụp ảnh OCR quét chữ ấn luôn cho toàn bộ b26–b31 — 19/11/2026, Dán nhiều proxy cách nhau bằng dấu cách — 14/11/2026 (+8 more)

### Community 84 - "settings"
Cohesion: 0.17
Nodes (4): tap_action(), read(), read(), settings()

### Community 85 - "._run"
Cohesion: 0.20
Nodes (7): 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Điều kiện dừng

### Community 86 - "File dự án mà Graphify không phân tích trực tiếp"
Cohesion: 0.40
Nodes (5): File dự án mà Graphify không phân tích trực tiếp, .gitignore, Launch Swarmote Tool.pyw, pyproject.toml, Ảnh PNG trong dự án

### Community 87 - "subprocess"
Cohesion: 0.07
Nodes (25): main(), main(), default_path(), load_settings(), save_settings(), settings_path(), create_shortcut(), relaunch_command() (+17 more)

### Community 89 - "._start_post_menu"
Cohesion: 0.11
Nodes (13): validate_card(), AppSettings, Dán bảng Amazon có ghi chú thẻ live và URL OTP escaped — 14/11/2026, Trạng thái kiểm chứng và giới hạn, MoreLoginIntegrationTests, __init__(), __init__(), __init__() (+5 more)

### Community 90 - "Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy"
Cohesion: 0.40
Nodes (4): Giới hạn kiểm chứng, Hành vi, Phương án, Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy

### Community 91 - "Biên bản kiểm tra thực tế — 2026-11-12"
Cohesion: 0.08
Nodes (25): b6 Country US +1 — 14/11/2026, B6 cuộn quốc gia và chọn lại — 13/11/2026, Biên bản kiểm tra thực tế — 2026-11-12, Cài và đo UiAutomator2 theo phê duyệt mới — 13/11/2026, Dừng riêng một máy — 14/11/2026, Focus ô nhập b4–b11 — 14/11/2026, Ghim taskbar — 13/11/2026, Giao diện sáng, dễ đọc — 2026-11-13 (+17 more)

### Community 92 - "Phone"
Cohesion: 0.40
Nodes (4): Phone, StartCoordinator, MoreLoginStartTests, ready()

### Community 93 - "CloudPhone"
Cohesion: 0.10
Nodes (8): CloudPhone, build_two_fa_setup_steps(), totp_code(), node(), TwoFASetupFlowTests, wait_target(), tap(), wait_target()

### Community 94 - "extract_valid_proxies"
Cohesion: 0.11
Nodes (4): extract_valid_proxies(), parse_bulk_payload(), Value, FlexibleInputTests

### Community 95 - "two_fa_setup_flow.py"
Cohesion: 0.07
Nodes (46): lines(), _proxy_rows(), cloud_screenshot(), swarmote_adb_path(), ToolError, _scroll(), _size(), build_login_two_fa_checkpoint() (+38 more)

### Community 96 - "prepare.py"
Cohesion: 0.09
Nodes (17): close_all(), _tap(), _sms_host(), _post(), _adb_command(), close_bridge(), connect_adb(), ensure_amazon_installed() (+9 more)

### Community 97 - "_proxy_postal_prefix"
Cohesion: 0.48
Nodes (3): _proxy_postal_prefix(), controls(), ProxyPostalPrefixTests

### Community 98 - "Web browsing before Sign in Implementation Plan"
Cohesion: 0.29
Nodes (6): Execution record — 29/11/2026, Global Constraints, Review Focus, Task 1: Browse state, actions and reconciliation, Task 2: Documentation and graph, Web browsing before Sign in Implementation Plan

### Community 99 - ".test_missing_target_fallback_backs_then_uses_fresh_locale_text_on_all_modes_and_slots"
Cohesion: 0.25
Nodes (3): read(), back(), read()

### Community 100 - ".__init__"
Cohesion: 0.12
Nodes (7): save(), Settings hiện chậm — 14/11/2026, DesktopLayoutTests, __init__(), descendants(), __init__(), __init__()

### Community 101 - "Web b9a Distinct Products Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Review Focus, Task 1: State, reservation and live page guards, Task 2: B9a and resume, Task 3: Bàn giao và đồng bộ, Web b9a Distinct Products Implementation Plan

### Community 102 - "Giai đoạn 2 — bản thử State Machine riêng q7"
Cohesion: 0.50
Nodes (4): Cách thử bản pilot cũ (không áp dụng cho factory hiện hành), Giai đoạn 2 — bản thử State Machine riêng q7, Giới hạn, Sơ đồ

### Community 103 - "RegistrationState"
Cohesion: 0.03
Nodes (19): RegistrationState, build_random_steps(), finish_view(), build_tail_steps(), B1–b3 xem menu ngẫu nhiên cho 12 máy — 14/11/2026, MoreLoginRandomTests, read(), wait() (+11 more)

### Community 104 - "run_batch"
Cohesion: 0.09
Nodes (22): _phone_preparation_lock(), _prepare_phone(), _prepare_phone_locked(), progress(), stop_here(), run_batch(), fill_slots(), manually_selected() (+14 more)

### Community 110 - "PhoneReader"
Cohesion: 0.29
Nodes (6): phone_reader(), PhoneReader, fake_worker(), IsolationTests, duplicate(), production_worker_with_fake_android()

### Community 111 - "Tasks"
Cohesion: 0.25
Nodes (7): Global Constraints, Review Focus, Task 1: Mode selection and preparation, Task 2: Browser login authentication, Task 3: Handoff and graph, Tasks, Web Login Implementation Plan

### Community 112 - "Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện"
Cohesion: 0.40
Nodes (4): Giới hạn, Kịch bản, Phương án, Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện

### Community 113 - "Điều hướng hai dạng menu ba gạch"
Cohesion: 0.50
Nodes (4): Bằng chứng và phạm vi, Kiểm chứng, Quy tắc chạy, Điều hướng hai dạng menu ba gạch

### Community 114 - "Kiểm tra độ phủ Graphify — cập nhật 29/11/2026"
Cohesion: 0.67
Nodes (3): Cách kiểm tra sau mỗi sửa đổi, Giới hạn đã xác nhận, Kiểm tra độ phủ Graphify — cập nhật 29/11/2026

### Community 121 - "b9a"
Cohesion: 0.16
Nodes (32): _address_bar(), _amazon_url(), _blocking_overlay(), _box(), _browse_body(), _browse_wait(), b2(), b2a() (+24 more)

### Community 124 - "_table_cells"
Cohesion: 0.27
Nodes (4): BulkRecord, _markdown_cell_text(), _table_cells(), _url_from_cell()

### Community 127 - "PostMenuStep"
Cohesion: 0.09
Nodes (5): resume_common_index(), PostMenuStep, ResumeRegistrationStateTests, factory(), factory()

### Community 128 - "OTP_DESIGN.md"
Cohesion: 0.50
Nodes (3): Nối vào bước tạo tài khoản sau khi xác minh màn hình Amazon, Thiết kế OTP cho từng Profile, Đã chuẩn bị

### Community 133 - "window.py"
Cohesion: 0.33
Nodes (4): watch_viewer(), show_phone_window(), show_phone_window_async(), run()

## Knowledge Gaps
- **1 isolated node(s):** `amazon-android-tool`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 780 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **33 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `two_fa_setup_flow.py` to `start_device`, `FlowRecoveryTests`, `marketplace_flow.py`, `Window`, `build_change_us_steps`, `RunnerTests`, `AttemptDeadline`, `otp.py`, `AddressDetailTests`, `desktop.py`, `StopResetTests`, `screen`, `ProfileRegistry`, `build_steps`, `.test_only_confirmed_target_names_are_selected_for_one_start_command`, `MarketplaceFlowTests`, `UiBackendTests`, `AttemptDeadline`, `.replace`, `build_random_steps`, `build_common_steps`, `_visible`, `._refresh_devices`, `ProxyConfig`, `BatchDraft`, `account_flow.py`, `batch.py`, `Q1FlowTests`, `vision.py`, `BulkInputTests`, `route_list_menu`, `CountryRecoveryTests`, `Q3Q4FlowTests`, `build_create_address_steps`, `MoreLoginRegistrationTests`, `cli.py`, `prepare.py`, `RunJob`, `CloudBridgeTests`, `retry_preparation`, `build_reload_payment_steps`, `q7_state_machine.py`, `open_home_menu`, `parse_column`, `ToolError`, `ProfilesNavigationTests`, `start_device`, `build_web_reg_steps`, `swarmote_desktop.py`, `desktop.py`, `_read_hierarchy`, `cloud_adb`, `._run`, `subprocess`, `._start_post_menu`, `CloudPhone`, `extract_valid_proxies`, `prepare.py`, `RegistrationState`, `run_batch`, `_ScreenWaitExpired`, `.test_selected_stop_finishes_install_before_stopping_that_phone`, `PhoneReader`, `.test_b11_taps_otp_field_even_when_provider_read_fails`, `test_resume_state.py`, `b9a`, `_table_cells`, `PostMenuStep`?**
  _High betweenness centrality (0.306) - this node is a cross-community bridge._
- **Are the 85 inferred relationships involving `ToolError` (e.g. with `_morelogin_adb_online()` and `_read_nodes_once()`) actually correct?**
  _`ToolError` has 85 INFERRED edges - model-reasoned connections that need verification._
- **What connects `amazon-android-tool` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `FlowRecoveryTests` be split into smaller, more focused modules?**
  _Cohesion score 0.12121212121212122 - nodes in this community are weakly interconnected._
- **Why does `Window` connect `Window` to `Proxy dự phòng trong RAM Implementation Plan`, `AttemptDeadline`, `desktop.py`, `StopResetTests`, `ProfileRegistry`, `CreateState`, `.replace`, `build_random_steps`, `Bàn giao trạng thái dự án — 13/11/2026`, `._refresh_devices`, `ProxyConfig`, `BatchDraft`, `SmoothScrollableFrame`, `list_cloud_phones`, `BulkInputTests`, `._build_main`, `Q3Q4FlowTests`, `MoreLoginRegistrationTests`, `RunJob`, `retry_preparation`, `IncrementalBatchTests`, `001 — Tách dữ liệu từng mẻ và đối chiếu số hàng`, `swarmote_desktop.py`, `desktop.py`, `._run`, `subprocess`, `MachineCell`, `._start_post_menu`, `Phone`, `CloudPhone`, `extract_valid_proxies`, `two_fa_setup_flow.py`, `prepare.py`, `.__init__`, `RegistrationState`, `test_resume_state.py`, `PostMenuStep`?**
  _High betweenness centrality (0.117) - this node is a cross-community bridge._
- **Are the 105 inferred relationships involving `CloudPhone` (e.g. with `build_common_steps()` and `_clear_name_input()`) actually correct?**
  _`CloudPhone` has 105 INFERRED edges - model-reasoned connections that need verification._
- **Should `marketplace_flow.py` be split into smaller, more focused modules?**
  _Cohesion score 0.12857142857142856 - nodes in this community are weakly interconnected._