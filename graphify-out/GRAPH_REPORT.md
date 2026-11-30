# Graph Report - bom4may  (2026-11-30)

## Corpus Check
- 156 files · ~209,591 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 2, .bat 1, .pyw 1)

## Summary
- 2776 nodes · 9729 edges · 111 communities (89 shown, 22 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 1413 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `c4a90abc`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- random_prefix.py
- Q1FlowTests
- settings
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
- BatchDraft
- amazon-android-tool
- Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ
- ._open_settings
- MarketplaceFlowTests
- RandomPrefixTests
- home_menu.py
- Điều hướng hai dạng menu ba gạch
- _type_field
- ChangeUsFlowTests
- q7_state_machine.py
- Nghiên cứu và tích hợp Swarmote
- cloud_adb
- WebAddressTests
- RegistrationState
- ToolError
- WebPostCreateTests
- PROJECT_INDEX.md
- RandomPrefixTests
- ui_backend.py
- Q1FlowTests
- web_reg_flow.py
- _visible
- ProfileRegistry
- build_create_address_steps
- main
- PhoneReader
- _read_nodes
- build_post_auth_steps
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
- VisionFieldTests
- Amazon Android Tool — Giai đoạn A/B
- Window
- cli.py
- StatusCell
- cli.py
- Amazon trên Swarmote
- Biên bản kiểm tra thực tế — 2026-11-12
- build_reload_payment_steps
- Bộ cài chia sẻ Windows x64
- CountryRecoveryTests
- amazon_is_foreground
- VERIFICATION.md
- _scroll_up
- run_batch
- CloudPhone
- Proxy dự phòng trong RAM Implementation Plan
- PROJECT_HANDOFF.md
- SafetyTests
- .__init__
- ProfilesNavigationTests
- _wait_after_sms
- bulk_input.py
- phone_window_layout.py
- Bàn giao dừng theo yêu cầu người dùng — 13/11/2026
- test_runner.py
- account_flow.py
- test_desktop_layout.py
- Web b9a Distinct Products Implementation Plan
- ExtendedRecoveryTests
- start_profile
- ensure_manager_ready
- batch.py
- adb
- parse_bulk_payload
- _CombinedStop
- _recognize
- _choose_tail_target
- GRAPH_AUDIT.md
- ._apply_bulk_text
- RunJob
- Giai đoạn 2 — bản thử State Machine riêng q7
- subprocess
- _ScreenWaitExpired
- Web browsing before Sign in Implementation Plan
- .test_missing_target_fallback_backs_then_uses_fresh_locale_text_on_all_modes_and_slots
- _proxy_postal_prefix
- _automatic_resume_slots
- build_q1_steps
- .test_both_modes_and_all_slots_share_one_continuation_extension_point
- Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện
- Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy
- PreparationProgressTests
- Tasks
- .test_b11_taps_otp_field_even_when_provider_read_fails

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

## Communities (111 total, 22 thin omitted)

### Community 0 - "random_prefix.py"
Cohesion: 0.08
Nodes (27): scroll_view(), wait_until(), RecoverableStepError, build_random_steps(), browse(), action(), run_browse(), finish_view() (+19 more)

### Community 2 - "settings"
Cohesion: 0.09
Nodes (12): read(), adb(), read(), tap(), read(), read(), tap_action(), read() (+4 more)

### Community 4 - "ProxyConfig"
Cohesion: 0.16
Nodes (7): proxy_key(), ProxyReserve, ProxyConfig, proxy(), ProxyReserveTests, create(), create()

### Community 5 - "swarmote_desktop.py"
Cohesion: 0.07
Nodes (35): package_path(), _activate_manager(), _check_stop(), close_prior_profile_form(), _close_prior_profile_form(), collapse_apps_panel(), collapse_terminal_panel(), _create_profile_form() (+27 more)

### Community 6 - "RunnerTests"
Cohesion: 0.06
Nodes (14): RunnerTests, create(), resume(), create(), failed_start(), resume(), run(), run() (+6 more)

### Community 7 - "PostMenuStep"
Cohesion: 0.06
Nodes (21): route(), PostMenuSession, at_create_b13(), pause_if_requested(), PostMenuStep, Công tắc dừng trước b13 của luồng Tạo, Công việc, PostMenuTests (+13 more)

### Community 8 - "otp.py"
Cohesion: 0.09
Nodes (9): browser_launch_options(), extract_otp(), _NoRedirect, otp_token(), read_otp(), _read_otp_in_browser(), validate_otp_url(), OtpTests (+1 more)

### Community 9 - "build_create_address_detail_steps"
Cohesion: 0.12
Nodes (7): build_create_address_detail_steps(), AddressDetailTests, read(), adb(), tap(), read(), item()

### Community 10 - "003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật"
Cohesion: 0.08
Nodes (20): 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Quy trình đích, Rủi ro và bảo trì, Điều kiện dừng (+12 more)

### Community 11 - "Danh mục từng bước đã biết — 13/11/2026"
Cohesion: 0.06
Nodes (36): Bản thử q7 State Machine — 14/11/2026, Chung b10 — Chuyển WhatsApp sang SMS, Chung b11 — Lấy và gõ OTP SMS, Chung b11a — Chạm ô OTP trên màn SMS, Chung b11b — Xác minh đăng nhập hoặc bấm Create của luồng tạo, Chung b4 — Sign In từ menu, Chung b4a — Chạm ô SĐT, Chung b5 — Gõ số điện thoại (+28 more)

### Community 16 - "Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ"
Cohesion: 0.07
Nodes (29): 14 ảnh menu chung b1–b3 ngẫu nhiên — 14/11/2026, B16–b22 chung — Đổi marketplace sang United States (18/11/2026), B32–b39 — Reload Balance, thêm thẻ và địa chỉ thanh toán (21/11/2026), B6 — Hai ảnh đính kèm mới ngày 13/11/2026, Menu chung ảnh 01 — Danh sách chữ, Menu chung ảnh 02 — App Store bên phải sau khi Amazon mở, q1 b6 — US +1 hiện nhưng chạm không đóng hộp, 14/11/2026, q1 ảnh 01 — Menu và ba thẻ (+21 more)

### Community 17 - "._open_settings"
Cohesion: 0.15
Nodes (6): save(), Settings hiện chậm — 14/11/2026, __init__(), descendants(), __init__(), __init__()

### Community 18 - "MarketplaceFlowTests"
Cohesion: 0.13
Nodes (6): MarketplaceFlowTests, read(), pause(), read(), read(), node()

### Community 20 - "home_menu.py"
Cohesion: 0.12
Nodes (10): _confirm_menu_fallback(), _menu_evidence(), MenuReadUnavailable, _nodes(), budget(), open_home_menu(), ready_for_home_menu(), _tap() (+2 more)

### Community 21 - "Điều hướng hai dạng menu ba gạch"
Cohesion: 0.50
Nodes (4): Bằng chứng và phạm vi, Kiểm chứng, Quy tắc chạy, Điều hướng hai dạng menu ba gạch

### Community 22 - "_type_field"
Cohesion: 0.17
Nodes (4): enter_otp(), _type_field(), FlowRecoveryTests, form()

### Community 24 - "q7_state_machine.py"
Cohesion: 0.10
Nodes (16): ActionValidator, _already_reached_result(), build_q7_pilot_steps(), run(), _past_known_step(), RecoveryHandler, ResultVerifier, StateDeadline (+8 more)

### Community 25 - "Nghiên cứu và tích hợp Swarmote"
Cohesion: 0.40
Nodes (4): Hành vi có bằng chứng, Kiểm thử còn lại, Nghiên cứu và tích hợp Swarmote, Phần đã áp dụng

### Community 26 - "cloud_adb"
Cohesion: 0.09
Nodes (52): focus_otp(), _field(), _form_action(), _keyboard_visible(), _national_phone(), _tap_input(), _account_icon_from_image(), _after_back() (+44 more)

### Community 27 - "WebAddressTests"
Cohesion: 0.10
Nodes (4): AddressBrowser, WebAddressTests, timeout_after_back(), timeout_after_tap()

### Community 28 - "RegistrationState"
Cohesion: 0.08
Nodes (7): resume_common_index(), RegistrationState, build_random_steps(), finish_view(), B1–b3 xem menu ngẫu nhiên cho 12 máy — 14/11/2026, adb(), adb()

### Community 29 - "ToolError"
Cohesion: 0.19
Nodes (12): require_online(), _field_for_label(), fill_identifier(), fill_signup_form(), _nodes(), open_entry(), status(), _tap() (+4 more)

### Community 30 - "WebPostCreateTests"
Cohesion: 0.11
Nodes (3): PostCreateBrowser, WebPostCreateTests, claim()

### Community 31 - "PROJECT_INDEX.md"
Cohesion: 0.15
Nodes (9): Quy trình Swarmote hiện tại, Bản đồ repository, Luồng q1 từ menu ba gạch tới nhập OTP, Thử trên q1 đã có, Luồng q2 từ menu ba gạch, q3 — b1–b3 và nối luồng chung, q4 — Giỏ hàng, Pets, Home and DIY, q5 — ba thẻ riêng và b4–b11 chung (+1 more)

### Community 32 - "RandomPrefixTests"
Cohesion: 0.11
Nodes (4): RandomPrefixTests, adb(), adb(), adb()

### Community 33 - "ui_backend.py"
Cohesion: 0.13
Nodes (11): swarmote_adb_path(), swarmote_tunnel_owner(), _connect(), country_reverse_points(), country_scroll(), _failed(), read_tree(), ready() (+3 more)

### Community 35 - "web_reg_flow.py"
Cohesion: 0.05
Nodes (75): _new_prefix(), reconcile(), type_characters(), _account(), _address_bar(), _amazon_url(), _blocking_overlay(), _box() (+67 more)

### Community 36 - "_visible"
Cohesion: 0.09
Nodes (57): _bounds(), _text(), _visible(), _menu_visible(), _person(), _post_done_person(), _action(), _address_form() (+49 more)

### Community 38 - "ProfileRegistry"
Cohesion: 0.15
Nodes (6): ProfileRegistry, absent(), ProfileRegistryTests, lookup(), broken(), automatic()

### Community 39 - "build_create_address_steps"
Cohesion: 0.24
Nodes (4): build_create_address_steps(), CreateAddressFlowTests, read(), node()

### Community 40 - "main"
Cohesion: 0.18
Nodes (9): main(), main(), Đợt tăng tốc và tự phục hồi b4–b11 ngày 13/11/2026, File dự án mà Graphify không phân tích trực tiếp, .gitignore, Launch Swarmote Tool.pyw, pyproject.toml, Ảnh PNG trong dự án (+1 more)

### Community 41 - "PhoneReader"
Cohesion: 0.24
Nodes (7): phone_reader(), PhoneReader, ReaderResponseError, fake_worker(), IsolationTests, duplicate(), production_worker_with_fake_android()

### Community 42 - "_read_nodes"
Cohesion: 0.10
Nodes (51): _at_or_after(), confirmed_login_otp_nodes(), continue_number(), country(), finish_auto(), finish_create(), finish_login(), focus_phone() (+43 more)

### Community 43 - "build_post_auth_steps"
Cohesion: 0.20
Nodes (10): Hướng dẫn khi tiếp tục dự án, build_post_auth_steps(), Nhận diện giao diện lúc chạy, Nhập liệu và lỗi, Quy tắc tự động hóa sau menu ba gạch, Trạng thái hiện tại của dự án, Từng máy độc lập, Một quy luật để sửa mã về sau — 20/11/2026 (+2 more)

### Community 44 - "FakeControl"
Cohesion: 0.13
Nodes (5): ParallelInstallTests, PhoneWindow, FakeControl, InstallTests, descendants()

### Community 45 - "core.py"
Cohesion: 0.23
Nodes (12): app_data_dir(), avd_names(), create_avd(), doctor(), executable(), installed_image(), run(), sdk_root() (+4 more)

### Community 46 - "desktop_theme.py"
Cohesion: 0.17
Nodes (7): Button, Entry, FooterNote, HeaderWave, icon(), ui_font(), section_heading()

### Community 47 - "create_profile"
Cohesion: 0.14
Nodes (9): create_profile(), 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Điều kiện dừng (+1 more)

### Community 48 - "WebRegFlowTests"
Cohesion: 0.15
Nodes (8): AttemptDeadline, WebLoginFlowTests, amazon_home(), name_page(), node(), otp_page(), phone_page(), WebRegFlowTests

### Community 49 - "cli.py"
Cohesion: 0.27
Nodes (4): CountryRecoveryTests, read(), wait(), node()

### Community 50 - "Bàn giao trạng thái dự án — 13/11/2026"
Cohesion: 0.12
Nodes (15): set_tk_icon(), B6 danh sách quốc gia vẫn mở sau khi chọn — 13/11/2026, Bàn giao trạng thái dự án — 13/11/2026, Bản chính boom4may và bản dự phòng — 14/11/2026, Bộ cài offline chia sẻ — 14/11/2026, Cài đặt máy mới, Dừng riêng máy đang chọn — 14/11/2026, q3/q4 đã nối b1–b3 và thử đồng thời bốn luồng — 13/11/2026 (+7 more)

### Community 51 - "b1–b11 Reliability and Latency Implementation Plan"
Cohesion: 0.18
Nodes (10): b1–b11 Reliability and Latency Implementation Plan, Completion Criteria, File Map, Global Constraints, Review Focus, Task 1: Measure current step latency and classify existing failures, Task 2: Define safe retry, reconcile, pause, and stop behavior, Task 3: Reduce redundant UI reads and unnecessary waits (+2 more)

### Community 52 - "vision.py"
Cohesion: 0.12
Nodes (10): _bounds(), _canonical_text(), _compact(), _field_contents(), _field_is_blank(), _join_wrapped_categories(), _normalize(), ocr_nodes() (+2 more)

### Community 53 - "Danh mục ảnh nằm trong dự án"
Cohesion: 0.18
Nodes (11): amazon_android/assets/icons/, amazon_android/assets/obsidian_prism.png, amazon_android/assets/swarmote_tool_square.png và swarmote_tool.ico, assets/ui_history/machine7_input_before.png, assets/ui_history/reset_check.png, assets/ui_history/ui-12.png, assets/ui_history/ui_palette_preview.png, assets/ui_history/ui-preview.png (+3 more)

### Community 54 - "VisionFieldTests"
Cohesion: 0.24
Nodes (3): _input_box(), detection(), VisionFieldTests

### Community 55 - "Amazon Android Tool — Giai đoạn A/B"
Cohesion: 0.29
Nodes (7): Amazon Android Tool — Giai đoạn A/B, Cài trên máy Windows mới, Dán nhiều proxy, Sử dụng, Trạng thái nghiệm thu, Yêu cầu, Điện thoại đám mây Swarmote

### Community 56 - "Window"
Cohesion: 0.11
Nodes (3): Window, Dán bảng Amazon có ghi chú thẻ live và URL OTP escaped — 14/11/2026, Trạng thái kiểm chứng và giới hạn

### Community 57 - "cli.py"
Cohesion: 0.23
Nodes (7): main(), parser(), report(), get_device(), print_json(), Store, inspect()

### Community 58 - "StatusCell"
Cohesion: 0.09
Nodes (4): MachineCell, StatusCell, TableText, Tooltip

### Community 59 - "cli.py"
Cohesion: 0.28
Nodes (19): adb(), available_memory_mb(), check_play(), configure_avd(), connected_devices(), Device, device_avd_name(), device_resources() (+11 more)

### Community 60 - "Amazon trên Swarmote"
Cohesion: 0.33
Nodes (5): Amazon trên Swarmote, Người dùng và công việc, Nền tảng, Điều chưa xác minh, Định hướng ngôn ngữ nếu xây dựng lại — 23/11/2026

### Community 61 - "Biên bản kiểm tra thực tế — 2026-11-12"
Cohesion: 0.07
Nodes (27): b6 Country US +1 — 14/11/2026, B6 cuộn quốc gia và chọn lại — 13/11/2026, Biên bản kiểm tra thực tế — 2026-11-12, Cài và đo UiAutomator2 theo phê duyệt mới — 13/11/2026, Cập nhật luồng mẻ trước đó — 2026-11-13, Dừng riêng một máy — 14/11/2026, Focus ô nhập b4–b11 — 14/11/2026, Ghim taskbar — 13/11/2026 (+19 more)

### Community 62 - "build_reload_payment_steps"
Cohesion: 0.13
Nodes (9): build_reload_payment_steps(), node(), ReloadPaymentTests, adb(), wait(), read(), read(), read() (+1 more)

### Community 63 - "Bộ cài chia sẻ Windows x64"
Cohesion: 0.50
Nodes (3): Dựng lại, Nguồn thành phần, ZIP chạy độc lập trên Windows x64

### Community 64 - "CountryRecoveryTests"
Cohesion: 0.07
Nodes (14): animations_enabled(), SmoothScrollableFrame, Bố cục, Bố cục được áp dụng, Chữ và tiến độ, Giao diện vận hành, Hướng thị giác, Kiểm chứng và phạm vi (+6 more)

### Community 65 - "amazon_is_foreground"
Cohesion: 0.12
Nodes (10): amazon_is_foreground(), cloud_serials(), open_amazon(), foreground(), probe(), prop(), reported_installer(), scan() (+2 more)

### Community 66 - "VERIFICATION.md"
Cohesion: 0.13
Nodes (13): Kết luận và tích hợp, Kết quả thực tế, So sánh bộ đọc trên q1 — 13/11/2026, Thành phần thiết bị, b1–b3 bắt buộc có ba cú bấm — 14/11/2026, b1–b3 ngẫu nhiên cho 12 máy — 14/11/2026, b1–b3 ngẫu nhiên trên 12 máy, không dùng OCR — 14/11/2026, b6 cuộn tới đáy rồi vuốt ngược — 14/11/2026 (+5 more)

### Community 67 - "_scroll_up"
Cohesion: 0.48
Nodes (7): _scroll_up(), open_menu(), read_menu(), return_to_menu(), view(), action(), visit_seconds()

### Community 68 - "run_batch"
Cohesion: 0.09
Nodes (20): emit(), _phone_preparation_lock(), _prepare_phone(), _prepare_phone_locked(), progress(), retry_preparation(), run_batch(), fill_slots() (+12 more)

### Community 69 - "CloudPhone"
Cohesion: 0.10
Nodes (10): CloudPhone, category_action(), build_q3_steps(), build_q4_steps(), build_q5_steps(), MenuReturnTests, Q3Q4FlowTests, Q5FlowTests (+2 more)

### Community 70 - "Proxy dự phòng trong RAM Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Proxy dự phòng trong RAM Implementation Plan, Review Focus, Task 1: Pool và dán dự phòng, Task 2: Cấp phát và vòng đời mẻ, Task 3: Bố cục hẹp và xác minh

### Community 71 - "PROJECT_HANDOFF.md"
Cohesion: 0.09
Nodes (20): visit(), Nối vào bước tạo tài khoản sau khi xác minh màn hình Amazon, Thiết kế OTP cho từng Profile, Đã chuẩn bị, b1–b3 ngẫu nhiên cho q1–q12 — 14/11/2026, B4–b11 chạy đồng thời và OCR — 14/11/2026, b6 US +1 còn mở sau bốn cú chạm — 14/11/2026, Bản thử State Machine q7 và b1–b3 mở mục con — 14/11/2026 (+12 more)

### Community 73 - ".__init__"
Cohesion: 0.22
Nodes (6): create_shortcut(), relaunch_command(), runtime(), set_process_identity(), set_window_identity(), WindowsIdentityTests

### Community 74 - "ProfilesNavigationTests"
Cohesion: 0.09
Nodes (12): control(), ProfilesNavigationTests, descendants(), descendants(), invoke(), descendants(), descendants(), descendants() (+4 more)

### Community 76 - "bulk_input.py"
Cohesion: 0.13
Nodes (8): BulkRecord, lines(), _markdown_cell_text(), parse_column(), _proxy_rows(), _table_cells(), _url_from_cell(), Dán nhiều proxy cách nhau bằng dấu cách — 14/11/2026

### Community 77 - "phone_window_layout.py"
Cohesion: 0.14
Nodes (5): arrange_on_open(), _row_if_fits(), _sort_key(), _tiles(), PhoneWindowLayoutTests

### Community 78 - "Bàn giao dừng theo yêu cầu người dùng — 13/11/2026"
Cohesion: 0.29
Nodes (6): Bàn giao dừng theo yêu cầu người dùng — 13/11/2026, Bối cảnh đã hoàn tất trước lỗi hiện tại, Cách tiếp tục, Kiểm chứng gần nhất, Lỗi chính chưa xử lý xong, Yêu cầu mới nhất

### Community 79 - "test_runner.py"
Cohesion: 0.16
Nodes (8): default_path(), load_settings(), save_settings(), settings_path(), _profile_row_status(), ProfileLookupError, ProfileNotFound, Thiết kế yêu cầu

### Community 80 - "account_flow.py"
Cohesion: 0.08
Nodes (29): _ActionNotResolved, _country_full_row(), _country_nodes(), _CountryReadStop, _parse_ui_nodes(), _read_hierarchy(), _read_login_sms_visual(), _read_nodes_once() (+21 more)

### Community 81 - "test_desktop_layout.py"
Cohesion: 0.15
Nodes (4): startup_geometry(), state_style(), status_title(), DesktopLayoutTests

### Community 82 - "Web b9a Distinct Products Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Review Focus, Task 1: State, reservation and live page guards, Task 2: B9a and resume, Task 3: Bàn giao và đồng bộ, Web b9a Distinct Products Implementation Plan

### Community 83 - "ExtendedRecoveryTests"
Cohesion: 0.18
Nodes (6): ExtendedRecoveryTests, fail(), read(), read(), read(), menu()

### Community 84 - "start_profile"
Cohesion: 0.06
Nodes (24): verify_menu_open(), validate_card(), ToolError, _start_and_confirm(), check_stop(), _main_window(), collect(), _one() (+16 more)

### Community 85 - "ensure_manager_ready"
Cohesion: 0.28
Nodes (4): ensure_manager_ready(), ProfileManagerWindowError, ManagerStartupTests, unavailable()

### Community 86 - "batch.py"
Cohesion: 0.32
Nodes (5): BatchItem, parse_proxy_line(), prepare_five(), ready_for_registration(), BatchSafetyTests

### Community 87 - "adb"
Cohesion: 0.07
Nodes (7): browse(), adb(), read(), tap(), adb(), wait(), tap()

### Community 90 - "_recognize"
Cohesion: 0.21
Nodes (6): _engine(), _recognize(), check(), ParallelOcrTests, engine(), read()

### Community 91 - "_choose_tail_target"
Cohesion: 0.25
Nodes (4): _choose_tail_target(), _TailChoicesExhausted, choose(), choose()

### Community 92 - "GRAPH_AUDIT.md"
Cohesion: 0.67
Nodes (3): Cách kiểm tra sau mỗi sửa đổi, Giới hạn đã xác nhận, Kiểm tra độ phủ Graphify — cập nhật 29/11/2026

### Community 93 - "._apply_bulk_text"
Cohesion: 0.11
Nodes (8): 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Thiết kế yêu cầu, Điều kiện dừng

### Community 94 - "RunJob"
Cohesion: 0.07
Nodes (12): AccountData, RunJob, AppSettings, DesktopResumeTests, apartment_type(), PreparationThreadsTests, run(), install() (+4 more)

### Community 95 - "Giai đoạn 2 — bản thử State Machine riêng q7"
Cohesion: 0.40
Nodes (5): Cách thử bản pilot cũ (không áp dụng cho factory hiện hành), Giai đoạn 2 — bản thử State Machine riêng q7, Giới hạn, Phạm vi và quan hệ với luồng cũ, Sơ đồ

### Community 96 - "subprocess"
Cohesion: 0.17
Nodes (12): main(), check_runtime(), main(), verify(), _app_installed(), _app_paths(), _check_external_apps(), _install_python_dependencies() (+4 more)

### Community 98 - "Web browsing before Sign in Implementation Plan"
Cohesion: 0.29
Nodes (6): Execution record — 29/11/2026, Global Constraints, Review Focus, Task 1: Browse state, actions and reconciliation, Task 2: Documentation and graph, Web browsing before Sign in Implementation Plan

### Community 99 - ".test_missing_target_fallback_backs_then_uses_fresh_locale_text_on_all_modes_and_slots"
Cohesion: 0.25
Nodes (3): read(), back(), read()

### Community 100 - "_proxy_postal_prefix"
Cohesion: 0.48
Nodes (3): _proxy_postal_prefix(), controls(), ProxyPostalPrefixTests

### Community 105 - "Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện"
Cohesion: 0.40
Nodes (4): Giới hạn, Kịch bản, Phương án, Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện

### Community 106 - "Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy"
Cohesion: 0.40
Nodes (4): Giới hạn kiểm chứng, Hành vi, Phương án, Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy

### Community 111 - "Tasks"
Cohesion: 0.25
Nodes (7): Global Constraints, Review Focus, Task 1: Mode selection and preparation, Task 2: Browser login authentication, Task 3: Handoff and graph, Tasks, Web Login Implementation Plan

## Knowledge Gaps
- **1 isolated node(s):** `amazon-android-tool`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 678 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `start_profile` to `random_prefix.py`, `Q1FlowTests`, `BulkInputTests`, `ProxyConfig`, `swarmote_desktop.py`, `RunnerTests`, `PostMenuStep`, `otp.py`, `build_create_address_detail_steps`, `account_flow.py`, `StopResetTests`, `BatchDraft`, `MarketplaceFlowTests`, `RandomPrefixTests`, `home_menu.py`, `_type_field`, `ChangeUsFlowTests`, `q7_state_machine.py`, `cloud_adb`, `RegistrationState`, `ToolError`, `RandomPrefixTests`, `ui_backend.py`, `Q1FlowTests`, `web_reg_flow.py`, `_visible`, `ProfileRegistry`, `build_create_address_steps`, `PhoneReader`, `_read_nodes`, `core.py`, `create_profile`, `WebRegFlowTests`, `cli.py`, `vision.py`, `Window`, `cli.py`, `cli.py`, `build_reload_payment_steps`, `amazon_is_foreground`, `_scroll_up`, `run_batch`, `CloudPhone`, `PROJECT_HANDOFF.md`, `ProfilesNavigationTests`, `_wait_after_sms`, `bulk_input.py`, `test_runner.py`, `account_flow.py`, `ExtendedRecoveryTests`, `ensure_manager_ready`, `batch.py`, `adb`, `parse_bulk_payload`, `_recognize`, `_choose_tail_target`, `._apply_bulk_text`, `RunJob`, `_ScreenWaitExpired`, `build_q1_steps`, `.test_b11_taps_otp_field_even_when_provider_read_fails`?**
  _High betweenness centrality (0.296) - this node is a cross-community bridge._
- **Are the 70 inferred relationships involving `ToolError` (e.g. with `_read_nodes_once()` and `_resume_address_payment_index()`) actually correct?**
  _`ToolError` has 70 INFERRED edges - model-reasoned connections that need verification._
- **What connects `amazon-android-tool` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `random_prefix.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07616892911010557 - nodes in this community are weakly interconnected._
- **Why does `Window` connect `Window` to `BulkInputTests`, `ProxyConfig`, `swarmote_desktop.py`, `PostMenuStep`, `account_flow.py`, `StopResetTests`, `BatchDraft`, `._open_settings`, `RandomPrefixTests`, `RandomPrefixTests`, `ProfileRegistry`, `main`, `desktop_theme.py`, `Bàn giao trạng thái dự án — 13/11/2026`, `StatusCell`, `CountryRecoveryTests`, `run_batch`, `CloudPhone`, `Proxy dự phòng trong RAM Implementation Plan`, `test_desktop_layout.py`, `start_profile`, `._apply_bulk_text`, `RunJob`, `._start_post_menu`, `PreparationProgressTests`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._
- **Are the 63 inferred relationships involving `AttemptDeadline` (e.g. with `build_common_steps()` and `_country_full_row()`) actually correct?**
  _`AttemptDeadline` has 63 INFERRED edges - model-reasoned connections that need verification._
- **Should `Q1FlowTests` be split into smaller, more focused modules?**
  _Cohesion score 0.07407407407407407 - nodes in this community are weakly interconnected._