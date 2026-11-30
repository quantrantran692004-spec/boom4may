# Graph Report - bom4may  (2026-11-29)

## Corpus Check
- 156 files · ~209,723 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 2, .bat 1, .pyw 1)

## Summary
- 2777 nodes · 9736 edges · 114 communities (95 shown, 19 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 1413 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `54c7551d`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- account_flow.py
- Q1FlowTests
- _visible
- BulkInputTests
- ProxyConfig
- swarmote_desktop.py
- RunnerTests
- PostMenuStep
- otp.py
- build_create_address_detail_steps
- 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật
- Danh mục từng bước đã biết — 13/11/2026
- StopResetTests
- AppSettings
- amazon-android-tool
- Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ
- ._open_settings
- MarketplaceFlowTests
- RandomPrefixTests
- build_web_reg_steps
- Điều hướng hai dạng menu ba gạch
- _type_field
- change_us_flow.py
- q7_state_machine.py
- Nghiên cứu và tích hợp Swarmote
- build_change_us_steps
- WebAddressTests
- RegistrationState
- ToolError
- WebPostCreateTests
- PROJECT_INDEX.md
- RandomPrefixTests
- ui_backend.py
- _find_scrolling
- web_reg_flow.py
- marketplace_flow.py
- ProfileRegistry
- build_create_address_steps
- main
- PhoneReader
- _read_nodes
- _tail_menu
- FakeControl
- core.py
- desktop_theme.py
- create_profile
- WebRegFlowTests
- cli.py
- Bàn giao trạng thái dự án — 13/11/2026
- b1–b11 Reliability and Latency Implementation Plan
- vision.py
- Danh mục ảnh nằm trong dự án
- _visual_form_button
- Amazon Android Tool — Giai đoạn A/B
- ._refresh_devices
- cli.py
- StatusCell
- cli.py
- Amazon trên Swarmote
- Biên bản kiểm tra thực tế — 2026-11-12
- build_reload_payment_steps
- Bộ cài chia sẻ Windows x64
- CountryRecoveryTests
- CloudPhone
- VERIFICATION.md
- action
- run_batch
- AttemptDeadline
- ProxyTestFailed
- PROJECT_HANDOFF.md
- SafetyTests
- .__init__
- ProfilesNavigationTests
- _wait_after_sms
- bulk_input.py
- PostMenuSession
- _phone_window
- profile_status
- reload_payment_flow.py
- retry_preparation
- Web b9a Distinct Products Implementation Plan
- start_profile
- ProfileCreateNotSubmitted
- SharedStepRecoveryTests
- adb
- Web Address b10–b17 Implementation Plan
- _CombinedStop
- OTP_DESIGN.md
- .test_selected_phone_stops_after_current_step_and_resumes
- GRAPH_AUDIT.md
- Window
- RunJob
- Giai đoạn 2 — bản thử State Machine riêng q7
- subprocess
- _ScreenWaitExpired
- Web browsing before Sign in Implementation Plan
- PLAN.md
- _new_prefix
- .test_selected_stop_finishes_install_before_stopping_that_phone
- Swarmote V3 — đối chiếu ảnh mẫu 27/11/2026
- build_q1_steps
- .run
- Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện
- Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy
- WebBrowseTests
- MachineCell
- Tasks
- .test_b11_taps_otp_field_even_when_provider_read_fails
- 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 392 edges
2. `AttemptDeadline` - 267 edges
3. `CloudPhone` - 256 edges
4. `RegistrationState` - 204 edges
5. `RunJob` - 204 edges
6. `Window` - 125 edges
7. `build_common_steps()` - 116 edges
8. `PostMenuStep` - 106 edges
9. `PostMenuSession` - 97 edges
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
- `Phục hồi khi ô nhập chưa nhận focus ở b4–b11 — 14/11/2026` --references--> `_tap_input()`  [INFERRED]
  PROJECT_HANDOFF.md → amazon_android/account_flow.py

## Import Cycles
- None detected.

## Communities (114 total, 19 thin omitted)

### Community 0 - "account_flow.py"
Cohesion: 0.08
Nodes (31): _country_full_row(), _country_nodes(), _CountryReadStop, _keyboard_visible(), _parse_ui_nodes(), _read_hierarchy(), _read_login_sms_visual(), _read_nodes_once() (+23 more)

### Community 1 - "Q1FlowTests"
Cohesion: 0.10
Nodes (3): build_common_steps(), node(), Q1FlowTests

### Community 2 - "_visible"
Cohesion: 0.17
Nodes (23): _bounds(), _visible(), _menu_visible(), _action(), _address_form(), _addresses(), _bounded_native(), run() (+15 more)

### Community 3 - "BulkInputTests"
Cohesion: 0.06
Nodes (6): BulkRecord, parse_bulk_payload(), parse_column(), parse_records(), BulkInputTests, Value

### Community 4 - "ProxyConfig"
Cohesion: 0.16
Nodes (5): proxy_key(), ProxyReserve, ProxyConfig, proxy(), ProxyReserveTests

### Community 5 - "swarmote_desktop.py"
Cohesion: 0.12
Nodes (22): _activate_manager(), _check_stop(), _close_prior_profile_form(), collapse_apps_panel(), collapse_terminal_panel(), _create_profile_form(), _descendants(), inspect() (+14 more)

### Community 6 - "RunnerTests"
Cohesion: 0.07
Nodes (9): RunnerTests, create(), resume(), create(), failed_start(), run(), run(), run() (+1 more)

### Community 7 - "PostMenuStep"
Cohesion: 0.19
Nodes (5): current(), PostMenuStep, ResumeRegistrationStateTests, factory(), factory()

### Community 8 - "otp.py"
Cohesion: 0.09
Nodes (8): browser_launch_options(), extract_otp(), _NoRedirect, read_otp(), _read_otp_in_browser(), validate_otp_url(), OtpTests, PackagedBrowserTests

### Community 9 - "build_create_address_detail_steps"
Cohesion: 0.13
Nodes (8): build_create_address_detail_steps(), _street_field(), AddressDetailTests, read(), adb(), tap(), read(), item()

### Community 10 - "003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật"
Cohesion: 0.10
Nodes (15): 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Quy trình đích, Rủi ro và bảo trì, Điều kiện dừng (+7 more)

### Community 11 - "Danh mục từng bước đã biết — 13/11/2026"
Cohesion: 0.06
Nodes (35): Bản thử q7 State Machine — 14/11/2026, Chung b10 — Chuyển WhatsApp sang SMS, Chung b11 — Lấy và gõ OTP SMS, Chung b11a — Chạm ô OTP trên màn SMS, Chung b11b — Xác minh đăng nhập hoặc bấm Create của luồng tạo, Chung b16–b22 — Tài khoản và marketplace United States, Chung b4 — Sign In từ menu, Chung b4a — Chạm ô SĐT (+27 more)

### Community 14 - "AppSettings"
Cohesion: 0.11
Nodes (5): BatchDraft, _automatic_resume_slots(), AppSettings, BatchDraftTests, DesktopResumeTests

### Community 16 - "Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ"
Cohesion: 0.07
Nodes (28): B16–b22 chung — Đổi marketplace sang United States (18/11/2026), B32–b39 — Reload Balance, thêm thẻ và địa chỉ thanh toán (21/11/2026), B6 — Hai ảnh đính kèm mới ngày 13/11/2026, Menu chung ảnh 01 — Danh sách chữ, Menu chung ảnh 02 — App Store bên phải sau khi Amazon mở, q1 b6 — US +1 hiện nhưng chạm không đóng hộp, 14/11/2026, q1 ảnh 01 — Menu và ba thẻ, q1 ảnh 02 — Sign In cuối menu (+20 more)

### Community 17 - "._open_settings"
Cohesion: 0.12
Nodes (7): save(), Settings hiện chậm — 14/11/2026, DesktopLayoutTests, __init__(), descendants(), __init__(), __init__()

### Community 18 - "MarketplaceFlowTests"
Cohesion: 0.06
Nodes (24): MarketplaceFlowTests, read(), adb(), read(), tap(), read(), read(), pause() (+16 more)

### Community 19 - "RandomPrefixTests"
Cohesion: 0.09
Nodes (7): RegistrationState, build_tail_steps(), _choose_tail_target(), _TailChoicesExhausted, RandomPrefixTests, choose(), choose()

### Community 20 - "build_web_reg_steps"
Cohesion: 0.20
Nodes (32): _account(), build_web_reg_steps(), b1(), b10(), b14(), b15(), b16(), b17() (+24 more)

### Community 21 - "Điều hướng hai dạng menu ba gạch"
Cohesion: 0.50
Nodes (4): Bằng chứng và phạm vi, Kiểm chứng, Quy tắc chạy, Điều hướng hai dạng menu ba gạch

### Community 22 - "_type_field"
Cohesion: 0.13
Nodes (7): country(), focus_phone(), _same_country_position(), _tap_input(), _type_field(), FlowRecoveryTests, form()

### Community 23 - "change_us_flow.py"
Cohesion: 0.09
Nodes (16): _account_icon_from_image(), _after_back(), _browse(), b16(), guarded(), run(), _google_sheet(), _passkey_page() (+8 more)

### Community 24 - "q7_state_machine.py"
Cohesion: 0.09
Nodes (20): sign_in(), _menu(), _size(), ActionValidator, _already_reached_result(), build_q7_pilot_steps(), run(), _past_known_step() (+12 more)

### Community 25 - "Nghiên cứu và tích hợp Swarmote"
Cohesion: 0.40
Nodes (4): Hành vi có bằng chứng, Kiểm thử còn lại, Nghiên cứu và tích hợp Swarmote, Phần đã áp dụng

### Community 26 - "build_change_us_steps"
Cohesion: 0.13
Nodes (45): confirmed_login_otp_nodes(), continue_number(), enter_otp(), finish_auto(), finish_create(), finish_login(), focus_otp(), name() (+37 more)

### Community 27 - "WebAddressTests"
Cohesion: 0.10
Nodes (4): AddressBrowser, WebAddressTests, timeout_after_back(), timeout_after_tap()

### Community 28 - "RegistrationState"
Cohesion: 0.08
Nodes (10): Hướng dẫn khi tiếp tục dự án, resume_common_index(), build_post_auth_steps(), build_random_steps(), b6 cuộn chạm đáy rồi vuốt ngược nhẹ tìm US +1 — 14/11/2026, Một quy luật để sửa mã về sau — 20/11/2026, adb(), adb() (+2 more)

### Community 29 - "ToolError"
Cohesion: 0.16
Nodes (14): require_online(), ToolError, _field_for_label(), fill_identifier(), fill_signup_form(), _nodes(), open_entry(), status() (+6 more)

### Community 31 - "PROJECT_INDEX.md"
Cohesion: 0.23
Nodes (5): Bản đồ repository, Luồng q2 từ menu ba gạch, q3 — b1–b3 và nối luồng chung, q4 — Giỏ hàng, Pets, Home and DIY, q6 — Trang chủ, Giỏ hàng, menu và một thẻ

### Community 32 - "RandomPrefixTests"
Cohesion: 0.12
Nodes (4): RandomPrefixTests, adb(), adb(), adb()

### Community 33 - "ui_backend.py"
Cohesion: 0.07
Nodes (16): swarmote_adb_path(), swarmote_tunnel_owner(), arrange_on_open(), _row_if_fits(), _sort_key(), _tiles(), _connect(), country_reverse_points() (+8 more)

### Community 35 - "web_reg_flow.py"
Cohesion: 0.16
Nodes (30): _address_bar(), _amazon_url(), _blocking_overlay(), _box(), _browse_body(), _browse_wait(), b2a(), b2b() (+22 more)

### Community 36 - "marketplace_flow.py"
Cohesion: 0.14
Nodes (33): _text(), b5(), _observe(), _account_tab(), build_marketplace_steps(), run(), account_target(), back_and_read_text() (+25 more)

### Community 38 - "ProfileRegistry"
Cohesion: 0.13
Nodes (8): ProfileRegistry, _wait_for_web_profile(), ProfileNotFound, absent(), ProfileRegistryTests, lookup(), resume(), automatic()

### Community 39 - "build_create_address_steps"
Cohesion: 0.27
Nodes (4): build_create_address_steps(), CreateAddressFlowTests, read(), node()

### Community 40 - "main"
Cohesion: 0.20
Nodes (8): main(), Đợt tăng tốc và tự phục hồi b4–b11 ngày 13/11/2026, File dự án mà Graphify không phân tích trực tiếp, .gitignore, Launch Swarmote Tool.pyw, pyproject.toml, Ảnh PNG trong dự án, LauncherTests

### Community 41 - "PhoneReader"
Cohesion: 0.28
Nodes (6): phone_reader(), PhoneReader, ReaderResponseError, fake_worker(), IsolationTests, duplicate()

### Community 42 - "_read_nodes"
Cohesion: 0.09
Nodes (35): _at_or_after(), sign_in(), _ensure_menu(), home_visible(), menu_layout(), _read_nodes(), route_list_menu(), screen() (+27 more)

### Community 43 - "_tail_menu"
Cohesion: 0.10
Nodes (10): _tail_candidates(), _tail_input_action(), _tail_menu(), _tail_safe_page_choices(), Nhận diện giao diện lúc chạy, Nhập liệu và lỗi, Quy tắc tự động hóa sau menu ba gạch, Trạng thái hiện tại của dự án (+2 more)

### Community 44 - "FakeControl"
Cohesion: 0.10
Nodes (11): ready_for_home_menu(), install_amazon(), check_stop(), show_apps(), Đường mã cần xem tiếp, ParallelInstallTests, PhoneWindow, FakeControl (+3 more)

### Community 45 - "core.py"
Cohesion: 0.21
Nodes (12): app_data_dir(), avd_names(), create_avd(), doctor(), executable(), installed_image(), run(), sdk_root() (+4 more)

### Community 46 - "desktop_theme.py"
Cohesion: 0.13
Nodes (11): main(), Button, Entry, FooterNote, HeaderWave, icon(), startup_geometry(), state_style() (+3 more)

### Community 47 - "create_profile"
Cohesion: 0.11
Nodes (14): create_profile(), 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Điều kiện dừng, Giới hạn và lựa chọn cần xác minh (+6 more)

### Community 48 - "WebRegFlowTests"
Cohesion: 0.13
Nodes (7): WebLoginFlowTests, amazon_home(), name_page(), node(), otp_page(), phone_page(), WebRegFlowTests

### Community 49 - "cli.py"
Cohesion: 0.18
Nodes (5): _scroll_up(), CountryRecoveryTests, read(), wait(), node()

### Community 50 - "Bàn giao trạng thái dự án — 13/11/2026"
Cohesion: 0.11
Nodes (14): B6 danh sách quốc gia vẫn mở sau khi chọn — 13/11/2026, Bàn giao trạng thái dự án — 13/11/2026, Bản chính boom4may và bản dự phòng — 14/11/2026, Bộ cài offline chia sẻ — 14/11/2026, Cài đặt máy mới, Dừng riêng máy đang chọn — 14/11/2026, q3/q4 đã nối b1–b3 và thử đồng thời bốn luồng — 13/11/2026, q5 b1–b3 riêng, b4–b11 chung — 14/11/2026 (+6 more)

### Community 51 - "b1–b11 Reliability and Latency Implementation Plan"
Cohesion: 0.18
Nodes (10): b1–b11 Reliability and Latency Implementation Plan, Completion Criteria, File Map, Global Constraints, Review Focus, Task 1: Measure current step latency and classify existing failures, Task 2: Define safe retry, reconcile, pause, and stop behavior, Task 3: Reduce redundant UI reads and unnecessary waits (+2 more)

### Community 52 - "vision.py"
Cohesion: 0.07
Nodes (19): _bounds(), _canonical_text(), _compact(), _engine(), _field_contents(), _field_is_blank(), _input_box(), _join_wrapped_categories() (+11 more)

### Community 53 - "Danh mục ảnh nằm trong dự án"
Cohesion: 0.18
Nodes (11): amazon_android/assets/icons/, amazon_android/assets/obsidian_prism.png, amazon_android/assets/swarmote_tool_square.png và swarmote_tool.ico, assets/ui_history/machine7_input_before.png, assets/ui_history/reset_check.png, assets/ui_history/ui-12.png, assets/ui_history/ui_palette_preview.png, assets/ui_history/ui-preview.png (+3 more)

### Community 54 - "_visual_form_button"
Cohesion: 0.47
Nodes (4): _ActionNotResolved, _visual_form_button(), _yellow_form_button(), Dự phòng dùng chung khi chạy song song — 14/11/2026

### Community 55 - "Amazon Android Tool — Giai đoạn A/B"
Cohesion: 0.29
Nodes (7): Amazon Android Tool — Giai đoạn A/B, Cài trên máy Windows mới, Dán nhiều proxy, Sử dụng, Trạng thái nghiệm thu, Yêu cầu, Điện thoại đám mây Swarmote

### Community 56 - "._refresh_devices"
Cohesion: 0.12
Nodes (3): validate_card(), otp_token(), Dán bảng Amazon có ghi chú thẻ live và URL OTP escaped — 14/11/2026

### Community 57 - "cli.py"
Cohesion: 0.16
Nodes (13): BatchItem, parse_proxy_line(), prepare_five(), main(), parser(), report(), cloud_serials(), scan() (+5 more)

### Community 58 - "StatusCell"
Cohesion: 0.13
Nodes (3): StatusCell, TableText, Tooltip

### Community 59 - "cli.py"
Cohesion: 0.28
Nodes (19): adb(), available_memory_mb(), check_play(), configure_avd(), connected_devices(), Device, device_avd_name(), device_resources() (+11 more)

### Community 60 - "Amazon trên Swarmote"
Cohesion: 0.33
Nodes (5): Amazon trên Swarmote, Người dùng và công việc, Nền tảng, Điều chưa xác minh, Định hướng ngôn ngữ nếu xây dựng lại — 23/11/2026

### Community 61 - "Biên bản kiểm tra thực tế — 2026-11-12"
Cohesion: 0.08
Nodes (24): b6 Country US +1 — 14/11/2026, B6 cuộn quốc gia và chọn lại — 13/11/2026, Biên bản kiểm tra thực tế — 2026-11-12, Cài và đo UiAutomator2 theo phê duyệt mới — 13/11/2026, Cập nhật luồng mẻ trước đó — 2026-11-13, Dừng riêng một máy — 14/11/2026, Focus ô nhập b4–b11 — 14/11/2026, Ghim taskbar — 13/11/2026 (+16 more)

### Community 62 - "build_reload_payment_steps"
Cohesion: 0.13
Nodes (9): build_reload_payment_steps(), node(), ReloadPaymentTests, adb(), wait(), read(), read(), read() (+1 more)

### Community 63 - "Bộ cài chia sẻ Windows x64"
Cohesion: 0.50
Nodes (3): Bộ cài chia sẻ Windows x64, Dựng lại, Nguồn thành phần

### Community 64 - "CountryRecoveryTests"
Cohesion: 0.12
Nodes (3): animations_enabled(), SmoothScrollableFrame, DesktopScrollTests

### Community 65 - "CloudPhone"
Cohesion: 0.07
Nodes (21): amazon_is_foreground(), CloudPhone, open_amazon(), package_path(), probe(), prop(), reported_installer(), _confirm_menu_fallback() (+13 more)

### Community 66 - "VERIFICATION.md"
Cohesion: 0.15
Nodes (11): Kết luận và tích hợp, Kết quả thực tế, So sánh bộ đọc trên q1 — 13/11/2026, Thành phần thiết bị, b1–b3 bắt buộc có ba cú bấm — 14/11/2026, b1–b3 ngẫu nhiên cho 12 máy — 14/11/2026, b1–b3 ngẫu nhiên trên 12 máy, không dùng OCR — 14/11/2026, b6 cuộn tới đáy rồi vuốt ngược — 14/11/2026 (+3 more)

### Community 67 - "action"
Cohesion: 0.08
Nodes (23): scroll_view(), wait_until(), finish_view(), browse(), action(), browse_view(), finish_view(), open_menu() (+15 more)

### Community 68 - "run_batch"
Cohesion: 0.08
Nodes (23): _phone_preparation_lock(), _prepare_phone(), _prepare_phone_locked(), stop_here(), run_batch(), fill_slots(), manually_selected(), refresh_slots() (+15 more)

### Community 69 - "AttemptDeadline"
Cohesion: 0.13
Nodes (5): AttemptDeadline, type_characters(), Bản thử State Machine q7 và b1–b3 mở mục con — 14/11/2026, MenuReturnTests, Q5FlowTests

### Community 70 - "ProxyTestFailed"
Cohesion: 0.14
Nodes (10): ProxyTestFailed, Global Constraints, Proxy dự phòng trong RAM Implementation Plan, Review Focus, Task 1: Pool và dán dự phòng, Task 2: Cấp phát và vòng đời mẻ, Task 3: Bố cục hẹp và xác minh, P05 — Test Proxy rồi Create (+2 more)

### Community 71 - "PROJECT_HANDOFF.md"
Cohesion: 0.13
Nodes (14): b1–b3 ngẫu nhiên cho q1–q12 — 14/11/2026, B4–b11 chạy đồng thời và OCR — 14/11/2026, b6 US +1 còn mở sau bốn cú chạm — 14/11/2026, Bỏ thời hạn tổng sau menu — 14/11/2026, Bổ sung đọc ảnh OCR và chạm trực tiếp dự phòng cho b26 khi uiautomator dump WebView lỗi — 19/11/2026, Cơ chế chụp ảnh OCR quét chữ ấn luôn cho toàn bộ b26–b31 — 19/11/2026, Không bỏ qua b1–b3 ngẫu nhiên; 14 ảnh menu mới — 14/11/2026, Phạm vi q1–q12 sau phản hồi người dùng — 14/11/2026 (+6 more)

### Community 73 - ".__init__"
Cohesion: 0.18
Nodes (8): create_shortcut(), relaunch_command(), runtime(), set_process_identity(), set_tk_icon(), set_window_identity(), Sửa shortcut ghim mở nhầm IDLE — 13/11/2026, WindowsIdentityTests

### Community 74 - "ProfilesNavigationTests"
Cohesion: 0.08
Nodes (15): close_prior_profile_form(), _open_profiles(), visible_profile_names(), control(), ProfilesNavigationTests, descendants(), descendants(), invoke() (+7 more)

### Community 76 - "bulk_input.py"
Cohesion: 0.15
Nodes (6): lines(), _markdown_cell_text(), _proxy_rows(), _table_cells(), _url_from_cell(), Dán nhiều proxy cách nhau bằng dấu cách — 14/11/2026

### Community 77 - "PostMenuSession"
Cohesion: 0.20
Nodes (4): PostMenuSession, PostMenuTests, first_step(), step()

### Community 78 - "_phone_window"
Cohesion: 0.08
Nodes (18): progress(), ensure_manager_ready(), _main_window(), collect(), _phone_window(), _progress_reporter(), report(), _swarmote_exe() (+10 more)

### Community 79 - "profile_status"
Cohesion: 0.15
Nodes (9): visible_lookup(), _start_and_confirm(), _profile_row_status(), profile_status(), ProfileLookupError, Thiết kế yêu cầu, Tự phục hồi lỗi tạm thời trong mẻ nhiều máy — 14/11/2026, broken() (+1 more)

### Community 80 - "reload_payment_flow.py"
Cohesion: 0.21
Nodes (13): _resume_address_payment_index(), _account_content(), run(), _read_text_region(), _add_button(), step(), _card_parts(), _field_target() (+5 more)

### Community 81 - "retry_preparation"
Cohesion: 0.17
Nodes (3): emit(), retry_preparation(), P03 — Mở form New Profile

### Community 82 - "Web b9a Distinct Products Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Review Focus, Task 1: State, reservation and live page guards, Task 2: B9a and resume, Task 3: Bàn giao và đồng bộ, Web b9a Distinct Products Implementation Plan

### Community 84 - "start_profile"
Cohesion: 0.08
Nodes (14): ProfileStartNotSubmitted, _select_profile_rows(), _selected_profile_names(), start_profile(), start_profiles_together(), _wait_for_selected(), Hàng đợi 4 máy với giới hạn 2 Running — 14/11/2026, delayed_start() (+6 more)

### Community 85 - "ProfileCreateNotSubmitted"
Cohesion: 0.18
Nodes (7): ProfileCountryUnknown, ProfileCreateNotSubmitted, ProfileManagerWindowError, unavailable(), failed(), create(), create()

### Community 86 - "SharedStepRecoveryTests"
Cohesion: 0.25
Nodes (5): SharedStepRecoveryTests, action(), action(), action(), action()

### Community 87 - "adb"
Cohesion: 0.07
Nodes (3): read(), tap(), wait()

### Community 88 - "Web Address b10–b17 Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Review Focus, Task 1: Selector và trạng thái Browser địa chỉ, Task 2: Nối bước và Tiếp tục, Task 3: Bàn giao và kiểm tra, Web Address b10–b17 Implementation Plan

### Community 90 - "OTP_DESIGN.md"
Cohesion: 0.50
Nodes (3): Nối vào bước tạo tài khoản sau khi xác minh màn hình Amazon, Thiết kế OTP cho từng Profile, Đã chuẩn bị

### Community 92 - "GRAPH_AUDIT.md"
Cohesion: 0.50
Nodes (3): Cách kiểm tra sau mỗi sửa đổi, Giới hạn đã xác nhận, Kiểm tra độ phủ Graphify — cập nhật 29/11/2026

### Community 93 - "Window"
Cohesion: 0.11
Nodes (3): Window, Các bước, PreparationProgressTests

### Community 94 - "RunJob"
Cohesion: 0.08
Nodes (11): build_q3_steps(), build_q4_steps(), AccountData, RunJob, apartment_type(), PreparationThreadsTests, run(), install() (+3 more)

### Community 95 - "Giai đoạn 2 — bản thử State Machine riêng q7"
Cohesion: 0.40
Nodes (5): Cách thử bản pilot cũ (không áp dụng cho factory hiện hành), Giai đoạn 2 — bản thử State Machine riêng q7, Giới hạn, Phạm vi và quan hệ với luồng cũ, Sơ đồ

### Community 96 - "subprocess"
Cohesion: 0.10
Nodes (17): default_path(), load_settings(), save_settings(), settings_path(), main(), check_runtime(), main(), verify() (+9 more)

### Community 98 - "Web browsing before Sign in Implementation Plan"
Cohesion: 0.29
Nodes (6): Execution record — 29/11/2026, Global Constraints, Review Focus, Task 1: Browse state, actions and reconciliation, Task 2: Documentation and graph, Web browsing before Sign in Implementation Plan

### Community 99 - "PLAN.md"
Cohesion: 0.20
Nodes (4): Quy trình Swarmote hiện tại, Luồng q1 từ menu ba gạch tới nhập OTP, Thử trên q1 đã có, q5 — ba thẻ riêng và b4–b11 chung

### Community 102 - "Swarmote V3 — đối chiếu ảnh mẫu 27/11/2026"
Cohesion: 0.17
Nodes (11): Bố cục, Bố cục được áp dụng, Chữ và tiến độ, Giao diện vận hành, Hướng thị giác, Kiểm chứng và phạm vi, Kích thước và cuộn, Phân tích màu ảnh mẫu (+3 more)

### Community 104 - ".run"
Cohesion: 0.13
Nodes (4): at_create_b13(), pause_if_requested(), Công tắc dừng trước b13 của luồng Tạo, Công việc

### Community 105 - "Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện"
Cohesion: 0.40
Nodes (4): Giới hạn, Kịch bản, Phương án, Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện

### Community 106 - "Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy"
Cohesion: 0.40
Nodes (4): Giới hạn kiểm chứng, Hành vi, Phương án, Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy

### Community 107 - "WebBrowseTests"
Cohesion: 0.11
Nodes (4): reconcile(), resume_web_index(), BrowserFixture, WebBrowseTests

### Community 111 - "Tasks"
Cohesion: 0.25
Nodes (7): Global Constraints, Review Focus, Task 1: Mode selection and preparation, Task 2: Browser login authentication, Task 3: Handoff and graph, Tasks, Web Login Implementation Plan

### Community 113 - "001 — Tách dữ liệu từng mẻ và đối chiếu số hàng"
Cohesion: 0.29
Nodes (7): 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Thiết kế yêu cầu, Điều kiện dừng

## Knowledge Gaps
- **1 isolated node(s):** `amazon-android-tool`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 678 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `account_flow.py`, `Q1FlowTests`, `_visible`, `BulkInputTests`, `ProxyConfig`, `swarmote_desktop.py`, `RunnerTests`, `PostMenuStep`, `otp.py`, `build_create_address_detail_steps`, `account_flow.py`, `StopResetTests`, `AppSettings`, `MarketplaceFlowTests`, `RandomPrefixTests`, `build_web_reg_steps`, `_type_field`, `change_us_flow.py`, `q7_state_machine.py`, `build_change_us_steps`, `RegistrationState`, `RandomPrefixTests`, `ui_backend.py`, `_find_scrolling`, `web_reg_flow.py`, `marketplace_flow.py`, `ProfileRegistry`, `build_create_address_steps`, `PhoneReader`, `_read_nodes`, `_tail_menu`, `FakeControl`, `core.py`, `desktop_theme.py`, `create_profile`, `WebRegFlowTests`, `cli.py`, `vision.py`, `_visual_form_button`, `._refresh_devices`, `cli.py`, `cli.py`, `build_reload_payment_steps`, `CloudPhone`, `action`, `run_batch`, `AttemptDeadline`, `ProfilesNavigationTests`, `_wait_after_sms`, `bulk_input.py`, `PostMenuSession`, `_phone_window`, `profile_status`, `reload_payment_flow.py`, `retry_preparation`, `start_profile`, `ProfileCreateNotSubmitted`, `Window`, `subprocess`, `_ScreenWaitExpired`, `_new_prefix`, `.test_selected_stop_finishes_install_before_stopping_that_phone`, `build_q1_steps`, `.run`, `.test_b11_taps_otp_field_even_when_provider_read_fails`?**
  _High betweenness centrality (0.300) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `ToolError` (e.g. with `_read_nodes_once()` and `_resume_address_payment_index()`) actually correct?**
  _`ToolError` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `amazon-android-tool` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `account_flow.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07744107744107744 - nodes in this community are weakly interconnected._
- **Why does `Window` connect `Window` to `BulkInputTests`, `ProxyConfig`, `PostMenuStep`, `account_flow.py`, `StopResetTests`, `AppSettings`, `._open_settings`, `RandomPrefixTests`, `ToolError`, `RandomPrefixTests`, `ProfileRegistry`, `desktop_theme.py`, `Bàn giao trạng thái dự án — 13/11/2026`, `._refresh_devices`, `StatusCell`, `CountryRecoveryTests`, `CloudPhone`, `run_batch`, `ProxyTestFailed`, `.__init__`, `PostMenuSession`, `retry_preparation`, `RunJob`, `.run`, `MachineCell`, `001 — Tách dữ liệu từng mẻ và đối chiếu số hàng`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `AttemptDeadline` (e.g. with `build_common_steps()` and `_country_full_row()`) actually correct?**
  _`AttemptDeadline` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Should `Q1FlowTests` be split into smaller, more focused modules?**
  _Cohesion score 0.09568627450980392 - nodes in this community are weakly interconnected._