# Graph Report - bom4may  (2026-11-29)

## Corpus Check
- 146 files · ~194,643 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 2, .bat 1, .pyw 1)

## Summary
- 2551 nodes · 9029 edges · 112 communities (89 shown, 23 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 1306 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9abbb89a`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- _scroll_up
- Q1FlowTests
- swarmote_desktop.py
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
- MarketplaceFlowTests
- amazon_is_foreground
- phone_window_layout.py
- Điều hướng hai dạng menu ba gạch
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
- _type_field
- build_create_address_steps
- main
- settings
- _read_nodes
- test_runner.py
- FakeControl
- desktop_theme.py
- Window
- screen
- _read_nodes_once
- cli.py
- bulk_input.py
- b1–b11 Reliability and Latency Implementation Plan
- desktop.py
- Danh mục ảnh nằm trong dự án
- ProfileRegistry
- Amazon Android Tool — Giai đoạn A/B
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
- _tail_menu
- Proxy dự phòng trong RAM Implementation Plan
- PROJECT_HANDOFF.md
- windows_identity.py
- MachineCell
- ProfilesNavigationTests
- cloud_adb
- desktop.py
- build_post_auth_steps
- SafetyTests
- ._start_post_menu
- reload_payment_flow.py
- swarmote_desktop.py
- PreparationProgressTests
- CloudPhone
- OTP_DESIGN.md
- ExtendedRecoveryTests
- .test_tail_child_waits_after_swipe_even_when_page_read_is_slow
- RegistrationState
- WebRegFlowTests
- _proxy_postal_prefix
- parse_bulk_payload
- retry_preparation
- GRAPH_AUDIT.md
- ._apply_bulk_text
- batch.py
- Giai đoạn 2 — bản thử State Machine riêng q7
- account_flow.py
- ._run
- AttemptDeadline
- OTP_DESIGN.md
- ensure_manager_ready
- .test_missing_target_fallback_backs_then_uses_fresh_locale_text_on_all_modes_and_slots
- _visual_form_button
- 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng
- .test_both_modes_and_all_slots_share_one_continuation_extension_point
- PLAN.md
- Q5_FLOW.md

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 380 edges
2. `CloudPhone` - 242 edges
3. `AttemptDeadline` - 241 edges
4. `RunJob` - 189 edges
5. `RegistrationState` - 174 edges
6. `Window` - 125 edges
7. `build_common_steps()` - 116 edges
8. `PostMenuStep` - 105 edges
9. `PostMenuSession` - 96 edges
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

## Communities (112 total, 23 thin omitted)

### Community 0 - "_scroll_up"
Cohesion: 0.36
Nodes (9): _scroll_up(), open_menu(), read_menu(), return_to_menu(), view(), visit(), action(), visit_seconds() (+1 more)

### Community 1 - "Q1FlowTests"
Cohesion: 0.05
Nodes (6): build_common_steps(), node(), Q1FlowTests, read(), provider_read(), read()

### Community 2 - "swarmote_desktop.py"
Cohesion: 0.07
Nodes (31): _activate_manager(), create_profile(), _create_profile_form(), _descendants(), inspect(), _invoke(), _main_window(), _one() (+23 more)

### Community 4 - "ProxyConfig"
Cohesion: 0.19
Nodes (6): current(), proxy_key(), ProxyReserve, ProxyConfig, proxy(), ProxyReserveTests

### Community 5 - "open_adb_shell"
Cohesion: 0.07
Nodes (33): open_amazon(), ready_for_home_menu(), _check_stop(), collapse_apps_panel(), collapse_terminal_panel(), install_amazon(), check_stop(), collect() (+25 more)

### Community 6 - "RunnerTests"
Cohesion: 0.07
Nodes (14): RunnerTests, create(), resume(), create(), failed_start(), resume(), run(), run() (+6 more)

### Community 7 - "PostMenuStep"
Cohesion: 0.07
Nodes (18): PostMenuSession, at_create_b13(), pause_if_requested(), PostMenuStep, Công tắc dừng trước b13 của luồng Tạo, Công việc, PostMenuTests, reconcile() (+10 more)

### Community 8 - "web_reg_flow.py"
Cohesion: 0.07
Nodes (40): cloud_screenshot(), reconcile(), browser_launch_options(), extract_otp(), _NoRedirect, read_otp(), _read_otp_in_browser(), wait_for_new_otp() (+32 more)

### Community 9 - "build_create_address_detail_steps"
Cohesion: 0.12
Nodes (7): build_create_address_detail_steps(), AddressDetailTests, read(), adb(), tap(), read(), item()

### Community 10 - "002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ"
Cohesion: 0.08
Nodes (20): 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Quy trình đích, Rủi ro và bảo trì, Điều kiện dừng (+12 more)

### Community 11 - "Danh mục từng bước đã biết — 13/11/2026"
Cohesion: 0.06
Nodes (35): Bản thử q7 State Machine — 14/11/2026, Chung b10 — Chuyển WhatsApp sang SMS, Chung b11 — Lấy và gõ OTP SMS, Chung b11a — Chạm ô OTP trên màn SMS, Chung b11b — Xác minh đăng nhập hoặc bấm Create của luồng tạo, Chung b16–b22 — Tài khoản và marketplace United States, Chung b4 — Sign In từ menu, Chung b4a — Chạm ô SĐT (+27 more)

### Community 14 - "CloudPhone"
Cohesion: 0.10
Nodes (14): _confirm_menu_fallback(), _menu_evidence(), MenuReadUnavailable, _nodes(), budget(), open_home_menu(), _tap(), Lỗi chạy song song q3 Terminal trùng / q1 chưa thấy menu — 14/11/2026 (+6 more)

### Community 16 - "Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ"
Cohesion: 0.07
Nodes (28): B16–b22 chung — Đổi marketplace sang United States (18/11/2026), B32–b39 — Reload Balance, thêm thẻ và địa chỉ thanh toán (21/11/2026), B6 — Hai ảnh đính kèm mới ngày 13/11/2026, Menu chung ảnh 01 — Danh sách chữ, Menu chung ảnh 02 — App Store bên phải sau khi Amazon mở, q1 b6 — US +1 hiện nhưng chạm không đóng hộp, 14/11/2026, q1 ảnh 01 — Menu và ba thẻ, q1 ảnh 02 — Sign In cuối menu (+20 more)

### Community 17 - "._open_settings"
Cohesion: 0.18
Nodes (5): Settings hiện chậm — 14/11/2026, __init__(), descendants(), __init__(), __init__()

### Community 18 - "MarketplaceFlowTests"
Cohesion: 0.16
Nodes (4): MarketplaceFlowTests, pause(), read(), node()

### Community 19 - "amazon_is_foreground"
Cohesion: 0.17
Nodes (3): amazon_is_foreground(), CloudBridgeTests, adb()

### Community 20 - "phone_window_layout.py"
Cohesion: 0.14
Nodes (5): arrange_on_open(), _row_if_fits(), _sort_key(), _tiles(), PhoneWindowLayoutTests

### Community 21 - "Điều hướng hai dạng menu ba gạch"
Cohesion: 0.50
Nodes (4): Bằng chứng và phạm vi, Kiểm chứng, Quy tắc chạy, Điều hướng hai dạng menu ba gạch

### Community 22 - "Q3Q4FlowTests"
Cohesion: 0.21
Nodes (3): build_q3_steps(), build_q4_steps(), Q3Q4FlowTests

### Community 23 - "_type_field"
Cohesion: 0.15
Nodes (37): confirmed_login_otp_nodes(), enter_otp(), finish_auto(), finish_create(), finish_login(), focus_otp(), focus_phone(), read_sms_form() (+29 more)

### Community 24 - "phone_window_layout.py"
Cohesion: 0.08
Nodes (19): sign_in(), _menu(), _size(), ActionValidator, _already_reached_result(), build_q7_pilot_steps(), run(), _past_known_step() (+11 more)

### Community 25 - "Nghiên cứu và tích hợp Swarmote"
Cohesion: 0.40
Nodes (4): Hành vi có bằng chứng, Kiểm thử còn lại, Nghiên cứu và tích hợp Swarmote, Phần đã áp dụng

### Community 26 - "marketplace_flow.py"
Cohesion: 0.20
Nodes (22): _account_tab(), build_marketplace_steps(), run(), account_target(), back_and_read_text(), foreground_ready(), recover_country_list(), _destination() (+14 more)

### Community 27 - "StatusCell"
Cohesion: 0.13
Nodes (3): StatusCell, TableText, Tooltip

### Community 28 - "core.py"
Cohesion: 0.24
Nodes (12): app_data_dir(), avd_names(), create_avd(), doctor(), executable(), installed_image(), run(), sdk_root() (+4 more)

### Community 29 - "change_us_flow.py"
Cohesion: 0.12
Nodes (21): _account_icon_from_image(), _after_back(), _browse(), b16(), b17(), b5(), guarded(), run() (+13 more)

### Community 30 - "subprocess"
Cohesion: 0.16
Nodes (14): print_json(), main(), check_runtime(), main(), verify(), _app_installed(), _app_paths(), _check_external_apps() (+6 more)

### Community 31 - "PROJECT_INDEX.md"
Cohesion: 0.20
Nodes (7): Bản đồ repository, Luồng q1 từ menu ba gạch tới nhập OTP, Thử trên q1 đã có, Luồng q2 từ menu ba gạch, q3 — b1–b3 và nối luồng chung, q4 — Giỏ hàng, Pets, Home and DIY, q6 — Trang chủ, Giỏ hàng, menu và một thẻ

### Community 32 - "RandomPrefixTests"
Cohesion: 0.12
Nodes (4): RandomPrefixTests, adb(), adb(), adb()

### Community 33 - "ui_backend.py"
Cohesion: 0.24
Nodes (8): swarmote_adb_path(), swarmote_tunnel_owner(), _connect(), _failed(), read_tree(), ready(), _session(), _Session

### Community 34 - "Swarmote V3 — đối chiếu ảnh mẫu 27/11/2026"
Cohesion: 0.17
Nodes (11): Bố cục, Bố cục được áp dụng, Chữ và tiến độ, Giao diện vận hành, Hướng thị giác, Kiểm chứng và phạm vi, Kích thước và cuộn, Phân tích màu ảnh mẫu (+3 more)

### Community 35 - "_choose_tail_target"
Cohesion: 0.29
Nodes (4): _choose_tail_target(), _TailChoicesExhausted, choose(), choose()

### Community 36 - "_visible"
Cohesion: 0.13
Nodes (32): _bounds(), _button(), _resume_address_payment_index(), _text(), _visible(), _menu_visible(), _action(), _address_form() (+24 more)

### Community 37 - "time"
Cohesion: 0.13
Nodes (16): verify_menu_open(), require_online(), ToolError, _field_for_label(), fill_identifier(), fill_signup_form(), _nodes(), open_entry() (+8 more)

### Community 38 - "_type_field"
Cohesion: 0.20
Nodes (3): _type_field(), FlowRecoveryTests, form()

### Community 39 - "build_create_address_steps"
Cohesion: 0.24
Nodes (4): build_create_address_steps(), CreateAddressFlowTests, read(), node()

### Community 40 - "main"
Cohesion: 0.16
Nodes (9): main(), main(), Đợt tăng tốc và tự phục hồi b4–b11 ngày 13/11/2026, File dự án mà Graphify không phân tích trực tiếp, .gitignore, Launch Swarmote Tool.pyw, pyproject.toml, Ảnh PNG trong dự án (+1 more)

### Community 41 - "settings"
Cohesion: 0.09
Nodes (14): read(), adb(), read(), tap(), read(), read(), read(), read() (+6 more)

### Community 42 - "_read_nodes"
Cohesion: 0.12
Nodes (29): _at_or_after(), sign_in(), _country_nodes(), _CountryReadStop, _ensure_menu(), _find_scrolling(), home_visible(), menu_layout() (+21 more)

### Community 43 - "test_runner.py"
Cohesion: 0.18
Nodes (6): save(), default_path(), load_settings(), save_settings(), settings_path(), SettingsTests

### Community 44 - "FakeControl"
Cohesion: 0.13
Nodes (5): ParallelInstallTests, PhoneWindow, FakeControl, InstallTests, descendants()

### Community 45 - "desktop_theme.py"
Cohesion: 0.11
Nodes (12): Button, Entry, FooterNote, HeaderWave, icon(), startup_geometry(), state_style(), status_title() (+4 more)

### Community 47 - "screen"
Cohesion: 0.12
Nodes (17): continue_number(), country(), name(), phone_number(), proceed(), send_sms(), skip_creation_for_login(), _read_login_sms_visual() (+9 more)

### Community 48 - "_read_nodes_once"
Cohesion: 0.10
Nodes (14): _read_nodes_once(), _read_visual_nodes(), _visible_edit_fields(), phone_reader(), PhoneReader, ReaderResponseError, _serve(), country_reverse_points() (+6 more)

### Community 49 - "cli.py"
Cohesion: 0.22
Nodes (5): _same_country_position(), CountryRecoveryTests, read(), wait(), node()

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
Nodes (6): ProfileRegistry, ProfileNotFound, absent(), ProfileRegistryTests, lookup(), broken()

### Community 55 - "Amazon Android Tool — Giai đoạn A/B"
Cohesion: 0.29
Nodes (7): Amazon Android Tool — Giai đoạn A/B, Cài trên máy Windows mới, Dán nhiều proxy, Sử dụng, Trạng thái nghiệm thu, Yêu cầu, Điện thoại đám mây Swarmote

### Community 57 - "start_device"
Cohesion: 0.27
Nodes (19): adb(), available_memory_mb(), check_play(), configure_avd(), connected_devices(), Device, device_avd_name(), device_resources() (+11 more)

### Community 59 - "cli.py"
Cohesion: 0.22
Nodes (8): main(), parser(), report(), cloud_serials(), scan(), get_device(), Store, Ẩn cửa sổ cmd khi gọi ADB — 2026-11-13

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
Cohesion: 0.09
Nodes (8): resume_common_index(), build_random_steps(), finish_view(), B1–b3 xem menu ngẫu nhiên cho 12 máy — 14/11/2026, adb(), adb(), adb(), adb()

### Community 66 - "VERIFICATION.md"
Cohesion: 0.17
Nodes (10): Kết luận và tích hợp, Kết quả thực tế, So sánh bộ đọc trên q1 — 13/11/2026, Thành phần thiết bị, b1–b3 bắt buộc có ba cú bấm — 14/11/2026, b1–b3 ngẫu nhiên cho 12 máy — 14/11/2026, b1–b3 ngẫu nhiên trên 12 máy, không dùng OCR — 14/11/2026, b6 cuộn tới đáy rồi vuốt ngược — 14/11/2026 (+2 more)

### Community 68 - ".test_single_row_paste_and_clear_touch_only_selected_failed_machine"
Cohesion: 0.12
Nodes (16): _phone_preparation_lock(), _prepare_phone(), _prepare_phone_locked(), progress(), stop_here(), run_batch(), fill_slots(), manually_selected() (+8 more)

### Community 69 - "_tail_menu"
Cohesion: 0.11
Nodes (12): action(), browse_view(), sign_in(), _menu(), _prefix_nodes(), _PrefixRecoveryStop, _restore_prefix_menu(), _size() (+4 more)

### Community 70 - "Proxy dự phòng trong RAM Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Proxy dự phòng trong RAM Implementation Plan, Review Focus, Task 1: Pool và dán dự phòng, Task 2: Cấp phát và vòng đời mẻ, Task 3: Bố cục hẹp và xác minh

### Community 71 - "PROJECT_HANDOFF.md"
Cohesion: 0.12
Nodes (15): b1–b3 ngẫu nhiên cho q1–q12 — 14/11/2026, B4–b11 chạy đồng thời và OCR — 14/11/2026, b6 US +1 còn mở sau bốn cú chạm — 14/11/2026, Bản thử State Machine q7 và b1–b3 mở mục con — 14/11/2026, Bỏ thời hạn tổng sau menu — 14/11/2026, Bổ sung đọc ảnh OCR và chạm trực tiếp dự phòng cho b26 khi uiautomator dump WebView lỗi — 19/11/2026, Cơ chế chụp ảnh OCR quét chữ ấn luôn cho toàn bộ b26–b31 — 19/11/2026, Không bỏ qua b1–b3 ngẫu nhiên; 14 ảnh menu mới — 14/11/2026 (+7 more)

### Community 72 - "windows_identity.py"
Cohesion: 0.16
Nodes (8): create_shortcut(), relaunch_command(), runtime(), set_process_identity(), set_tk_icon(), set_window_identity(), Sửa shortcut ghim mở nhầm IDLE — 13/11/2026, WindowsIdentityTests

### Community 74 - "ProfilesNavigationTests"
Cohesion: 0.13
Nodes (8): control(), ProfilesNavigationTests, descendants(), descendants(), invoke(), descendants(), descendants(), descendants()

### Community 75 - "cloud_adb"
Cohesion: 0.13
Nodes (16): _read_hierarchy(), b2(), cloud_adb(), foreground(), _bounded_native(), _new_prefix(), _scroll_country(), _size() (+8 more)

### Community 77 - "build_post_auth_steps"
Cohesion: 0.22
Nodes (9): Hướng dẫn khi tiếp tục dự án, build_post_auth_steps(), Nhận diện giao diện lúc chạy, Nhập liệu và lỗi, Quy tắc tự động hóa sau menu ba gạch, Trạng thái hiện tại của dự án, Từng máy độc lập, b6 cuộn chạm đáy rồi vuốt ngược nhẹ tìm US +1 — 14/11/2026 (+1 more)

### Community 80 - "reload_payment_flow.py"
Cohesion: 0.25
Nodes (11): _keyboard_visible(), _read_text_region(), _add_button(), step(), _card_parts(), _field_target(), _find(), _input() (+3 more)

### Community 81 - "swarmote_desktop.py"
Cohesion: 0.09
Nodes (12): ProfileStartNotSubmitted, _select_profile_rows(), _selected_profile_names(), start_profile(), start_profiles_together(), _wait_for_selected(), BatchStartTests, checkbox() (+4 more)

### Community 83 - "CloudPhone"
Cohesion: 0.07
Nodes (20): route_list_menu(), CloudPhone, package_path(), probe(), prop(), reported_installer(), route(), _first_point() (+12 more)

### Community 84 - "OTP_DESIGN.md"
Cohesion: 0.15
Nodes (13): B6 danh sách quốc gia vẫn mở sau khi chọn — 13/11/2026, Bàn giao trạng thái dự án — 13/11/2026, Bản chính boom4may và bản dự phòng — 14/11/2026, Bộ cài offline chia sẻ — 14/11/2026, Cài đặt máy mới, Dừng riêng máy đang chọn — 14/11/2026, Hàng đợi 4 máy với giới hạn 2 Running — 14/11/2026, q3/q4 đã nối b1–b3 và thử đồng thời bốn luồng — 13/11/2026 (+5 more)

### Community 85 - "ExtendedRecoveryTests"
Cohesion: 0.16
Nodes (5): _start_and_confirm(), ExtendedRecoveryTests, fail(), read(), read()

### Community 86 - ".test_tail_child_waits_after_swipe_even_when_page_read_is_slow"
Cohesion: 0.12
Nodes (4): browse(), read(), tap(), tap()

### Community 87 - "RegistrationState"
Cohesion: 0.12
Nodes (3): RegistrationState, build_tail_steps(), RandomPrefixTests

### Community 88 - "WebRegFlowTests"
Cohesion: 0.25
Nodes (6): amazon_home(), name_page(), node(), otp_page(), phone_page(), WebRegFlowTests

### Community 89 - "_proxy_postal_prefix"
Cohesion: 0.48
Nodes (3): _proxy_postal_prefix(), controls(), ProxyPostalPrefixTests

### Community 91 - "retry_preparation"
Cohesion: 0.17
Nodes (3): emit(), retry_preparation(), P03 — Mở form New Profile

### Community 92 - "GRAPH_AUDIT.md"
Cohesion: 0.50
Nodes (3): Cách kiểm tra sau mỗi sửa đổi, Giới hạn đã xác nhận, Kiểm tra độ phủ Graphify — cập nhật 26/11/2026

### Community 94 - "batch.py"
Cohesion: 0.40
Nodes (4): BatchItem, parse_proxy_line(), prepare_five(), BatchSafetyTests

### Community 95 - "Giai đoạn 2 — bản thử State Machine riêng q7"
Cohesion: 0.40
Nodes (5): Cách thử bản pilot cũ (không áp dụng cho factory hiện hành), Giai đoạn 2 — bản thử State Machine riêng q7, Giới hạn, Phạm vi và quan hệ với luồng cũ, Sơ đồ

### Community 96 - "account_flow.py"
Cohesion: 0.10
Nodes (11): _country_full_row(), _parse_ui_nodes(), _UiReadIncomplete, scroll_view(), wait_until(), RecoverableStepError, category_action(), build_q5_steps() (+3 more)

### Community 98 - "._run"
Cohesion: 0.20
Nodes (7): 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Điều kiện dừng

### Community 99 - "AttemptDeadline"
Cohesion: 0.13
Nodes (4): AttemptDeadline, ChangeUsFlowTests, node(), MenuReturnTests

### Community 100 - "OTP_DESIGN.md"
Cohesion: 0.50
Nodes (3): Nối vào bước tạo tài khoản sau khi xác minh màn hình Amazon, Thiết kế OTP cho từng Profile, Đã chuẩn bị

### Community 101 - "ensure_manager_ready"
Cohesion: 0.32
Nodes (3): ensure_manager_ready(), _swarmote_exe(), ManagerStartupTests

### Community 102 - ".test_missing_target_fallback_backs_then_uses_fresh_locale_text_on_all_modes_and_slots"
Cohesion: 0.25
Nodes (3): read(), back(), read()

### Community 103 - "_visual_form_button"
Cohesion: 0.43
Nodes (5): _ActionNotResolved, _form_action(), _visual_form_button(), _yellow_form_button(), Dự phòng dùng chung khi chạy song song — 14/11/2026

### Community 104 - "001 — Tách dữ liệu từng mẻ và đối chiếu số hàng"
Cohesion: 0.29
Nodes (7): 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Thiết kế yêu cầu, Điều kiện dừng

## Knowledge Gaps
- **1 isolated node(s):** `amazon-android-tool`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 615 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `time` to `_scroll_up`, `Q1FlowTests`, `swarmote_desktop.py`, `BulkInputTests`, `ProxyConfig`, `open_adb_shell`, `RunnerTests`, `PostMenuStep`, `web_reg_flow.py`, `build_create_address_detail_steps`, `unittest`, `StopResetTests`, `CloudPhone`, `MarketplaceFlowTests`, `amazon_is_foreground`, `_type_field`, `phone_window_layout.py`, `marketplace_flow.py`, `core.py`, `change_us_flow.py`, `RandomPrefixTests`, `ui_backend.py`, `_choose_tail_target`, `_visible`, `_type_field`, `build_create_address_steps`, `_read_nodes`, `test_runner.py`, `Window`, `screen`, `_read_nodes_once`, `cli.py`, `bulk_input.py`, `desktop.py`, `ProfileRegistry`, `start_device`, `cli.py`, `build_reload_payment_steps`, `build_random_steps`, `BatchDraft`, `.test_single_row_paste_and_clear_touch_only_selected_failed_machine`, `_tail_menu`, `ProfilesNavigationTests`, `cloud_adb`, `desktop.py`, `._start_post_menu`, `reload_payment_flow.py`, `swarmote_desktop.py`, `CloudPhone`, `ExtendedRecoveryTests`, `RegistrationState`, `parse_bulk_payload`, `retry_preparation`, `._apply_bulk_text`, `batch.py`, `account_flow.py`, `._run`, `AttemptDeadline`, `ensure_manager_ready`, `_visual_form_button`?**
  _High betweenness centrality (0.376) - this node is a cross-community bridge._
- **Are the 66 inferred relationships involving `ToolError` (e.g. with `_read_nodes_once()` and `_resume_address_payment_index()`) actually correct?**
  _`ToolError` has 66 INFERRED edges - model-reasoned connections that need verification._
- **What connects `amazon-android-tool` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Q1FlowTests` be split into smaller, more focused modules?**
  _Cohesion score 0.05183861082737487 - nodes in this community are weakly interconnected._
- **Why does `CloudPhone` connect `CloudPhone` to `_scroll_up`, `Q1FlowTests`, `swarmote_desktop.py`, `open_adb_shell`, `PostMenuStep`, `web_reg_flow.py`, `build_create_address_detail_steps`, `unittest`, `CloudPhone`, `MarketplaceFlowTests`, `amazon_is_foreground`, `Q3Q4FlowTests`, `_type_field`, `phone_window_layout.py`, `RandomPrefixTests`, `ui_backend.py`, `time`, `_type_field`, `build_create_address_steps`, `settings`, `_read_nodes`, `Window`, `screen`, `_read_nodes_once`, `cli.py`, `cli.py`, `build_reload_payment_steps`, `build_random_steps`, `.test_single_row_paste_and_clear_touch_only_selected_failed_machine`, `_tail_menu`, `cloud_adb`, `desktop.py`, `build_post_auth_steps`, `._start_post_menu`, `reload_payment_flow.py`, `ExtendedRecoveryTests`, `.test_tail_child_waits_after_swipe_even_when_page_read_is_slow`, `RegistrationState`, `WebRegFlowTests`, `account_flow.py`, `.test_manual_otp_repair_continues_with_confirmation_and_tail_for_both_modes`, `AttemptDeadline`, `.test_missing_target_fallback_backs_then_uses_fresh_locale_text_on_all_modes_and_slots`, `_visual_form_button`, `.test_both_modes_and_all_slots_share_one_continuation_extension_point`?**
  _High betweenness centrality (0.095) - this node is a cross-community bridge._
- **Are the 90 inferred relationships involving `CloudPhone` (e.g. with `build_common_steps()` and `_country_full_row()`) actually correct?**
  _`CloudPhone` has 90 INFERRED edges - model-reasoned connections that need verification._
- **Should `swarmote_desktop.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07474747474747474 - nodes in this community are weakly interconnected._