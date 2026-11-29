# Graph Report - bom4may  (2026-11-29)

## Corpus Check
- 148 files · ~200,950 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 5 file(s) not represented in the graph (top: (none) 2, .bat 1, .pyw 1)

## Summary
- 2637 nodes · 9334 edges · 103 communities (85 shown, 18 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 1353 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `9043c9df`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- random_prefix.py
- Q1FlowTests
- .test_tail_child_waits_after_swipe_even_when_page_read_is_slow
- BulkInputTests
- ProxyConfig
- open_adb_shell
- RunnerTests
- PostMenuStep
- otp.py
- build_create_address_detail_steps
- 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật
- Danh mục từng bước đã biết — 13/11/2026
- StopResetTests
- pathlib
- amazon-android-tool
- Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ
- ._open_settings
- MarketplaceFlowTests
- ensure_manager_ready
- settings
- MENU_ROUTING.md
- Q3Q4FlowTests
- change_us_flow.py
- q7_state_machine.py
- Nghiên cứu và tích hợp Swarmote
- _read_nodes_once
- StatusCell
- ._refresh_devices
- cloud_screenshot
- pathlib
- PROJECT_INDEX.md
- RandomPrefixTests
- ui_backend.py
- ToolError
- WebBrowseTests
- _visible
- ProfileRegistry
- build_web_reg_steps
- build_create_address_steps
- main
- test_isolated_reader.py
- account_flow.py
- web_reg_flow.py
- FakeControl
- run
- desktop_theme.py
- _find_scrolling
- WebRegFlowTests
- cli.py
- StatusCell
- b1–b11 Reliability and Latency Implementation Plan
- vision.py
- Danh mục ảnh nằm trong dự án
- build_random_steps
- Amazon Android Tool — Giai đoạn A/B
- cli.py
- open_home_menu
- .test_tail_resume_preserves_remaining_page_settle_before_swipe
- cli.py
- Amazon trên Swarmote
- Biên bản kiểm tra thực tế — 2026-11-12
- build_reload_payment_steps
- Bộ cài chia sẻ Windows x64
- CountryRecoveryTests
- CloudBridgeTests
- VERIFICATION.md
- type_characters
- run_batch
- ChangeUsFlowTests
- Proxy dự phòng trong RAM Implementation Plan
- PROJECT_HANDOFF.md
- .test_b10_stalled_whatsapp_pauses_only_affected_phone
- _choose_tail_target
- ProfilesNavigationTests
- doctor
- ToolError
- arrange_on_open
- Bàn giao dừng theo yêu cầu người dùng — 13/11/2026
- ._continue_profile
- cloud_adb
- ToolError
- ParallelNavigationRegressionTests
- RunJob
- OTP_DESIGN.md
- ExtendedRecoveryTests
- .test_country_text_backup_runs_only_after_existing_scroll_attempts_are_exhausted
- RegistrationState
- _ScreenWaitExpired
- SafetyTests
- OTP_DESIGN.md
- .test_both_modes_and_all_slots_share_one_continuation_extension_point
- GRAPH_AUDIT.md
- ._apply_bulk_text
- create_profile
- build_post_auth_steps
- core.py
- _proxy_postal_prefix
- Web browsing before Sign in Implementation Plan
- PreparationProgressTests
- .test_b11_taps_otp_field_even_when_provider_read_fails
- _visual_form_button
- CloudPhone

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 388 edges
2. `AttemptDeadline` - 252 edges
3. `CloudPhone` - 245 edges
4. `RunJob` - 193 edges
5. `RegistrationState` - 181 edges
6. `Window` - 125 edges
7. `build_common_steps()` - 116 edges
8. `PostMenuStep` - 106 edges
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

## Communities (103 total, 18 thin omitted)

### Community 0 - "random_prefix.py"
Cohesion: 0.06
Nodes (40): _scroll_up(), scroll_view(), wait_until(), amazon_is_foreground(), RecoverableStepError, browse(), action(), run_browse() (+32 more)

### Community 1 - "Q1FlowTests"
Cohesion: 0.08
Nodes (3): build_common_steps(), node(), Q1FlowTests

### Community 2 - ".test_tail_child_waits_after_swipe_even_when_page_read_is_slow"
Cohesion: 0.10
Nodes (4): browse(), read(), tap(), tap()

### Community 3 - "BulkInputTests"
Cohesion: 0.05
Nodes (7): BatchDraft, BulkRecord, parse_column(), parse_records(), BatchDraftTests, BulkInputTests, Value

### Community 4 - "ProxyConfig"
Cohesion: 0.16
Nodes (7): proxy_key(), ProxyReserve, ProxyConfig, proxy(), ProxyReserveTests, create(), create()

### Community 5 - "open_adb_shell"
Cohesion: 0.09
Nodes (32): open_amazon(), require_online(), ready_for_home_menu(), _tap(), _check_stop(), _close_prior_profile_form(), collapse_apps_panel(), collapse_terminal_panel() (+24 more)

### Community 6 - "RunnerTests"
Cohesion: 0.07
Nodes (11): RunnerTests, create(), resume(), create(), failed_start(), resume(), failed(), create() (+3 more)

### Community 7 - "PostMenuStep"
Cohesion: 0.09
Nodes (12): PostMenuSession, at_create_b13(), pause_if_requested(), PostMenuStep, Công tắc dừng trước b13 của luồng Tạo, Công việc, PostMenuTests, reconcile() (+4 more)

### Community 8 - "otp.py"
Cohesion: 0.10
Nodes (8): browser_launch_options(), extract_otp(), _NoRedirect, read_otp(), _read_otp_in_browser(), wait_for_new_otp(), OtpTests, PackagedBrowserTests

### Community 9 - "build_create_address_detail_steps"
Cohesion: 0.10
Nodes (10): build_create_address_detail_steps(), _new_prefix(), _street_field(), Tăng số lần thử đọc cây Android và bổ sung phương án dự phòng cho b23–b31 — 19/11/2026, AddressDetailTests, read(), adb(), tap() (+2 more)

### Community 10 - "003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật"
Cohesion: 0.08
Nodes (20): 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Quy trình đích, Rủi ro và bảo trì, Điều kiện dừng (+12 more)

### Community 11 - "Danh mục từng bước đã biết — 13/11/2026"
Cohesion: 0.05
Nodes (38): B1–B3 hiện hành — Ba lượt ngẫu nhiên q1–q12, Bản thử q7 State Machine — 14/11/2026, Chung b10 — Chuyển WhatsApp sang SMS, Chung b11 — Lấy và gõ OTP SMS, Chung b11a — Chạm ô OTP trên màn SMS, Chung b11b — Xác minh đăng nhập hoặc bấm Create của luồng tạo, Chung b16–b22 — Tài khoản và marketplace United States, Chung b4 — Sign In từ menu (+30 more)

### Community 14 - "pathlib"
Cohesion: 0.20
Nodes (6): create_shortcut(), relaunch_command(), runtime(), set_process_identity(), set_window_identity(), WindowsIdentityTests

### Community 16 - "Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ"
Cohesion: 0.07
Nodes (29): 14 ảnh menu chung b1–b3 ngẫu nhiên — 14/11/2026, B16–b22 chung — Đổi marketplace sang United States (18/11/2026), B32–b39 — Reload Balance, thêm thẻ và địa chỉ thanh toán (21/11/2026), B6 — Hai ảnh đính kèm mới ngày 13/11/2026, Menu chung ảnh 01 — Danh sách chữ, Menu chung ảnh 02 — App Store bên phải sau khi Amazon mở, q1 b6 — US +1 hiện nhưng chạm không đóng hộp, 14/11/2026, q1 ảnh 01 — Menu và ba thẻ (+21 more)

### Community 17 - "._open_settings"
Cohesion: 0.17
Nodes (6): save(), Settings hiện chậm — 14/11/2026, __init__(), descendants(), __init__(), __init__()

### Community 18 - "MarketplaceFlowTests"
Cohesion: 0.14
Nodes (7): MarketplaceFlowTests, read(), pause(), read(), tap_action(), read(), node()

### Community 19 - "ensure_manager_ready"
Cohesion: 0.15
Nodes (8): close_prior_profile_form(), ensure_manager_ready(), _main_window(), collect(), ProfileManagerWindowError, _swarmote_exe(), ManagerStartupTests, unavailable()

### Community 20 - "settings"
Cohesion: 0.09
Nodes (12): read(), read(), tap(), read(), read(), read(), read(), read() (+4 more)

### Community 21 - "MENU_ROUTING.md"
Cohesion: 0.23
Nodes (7): Bằng chứng và phạm vi, Kiểm chứng, Quy tắc chạy, Điều hướng hai dạng menu ba gạch, Luồng q1 từ menu ba gạch tới nhập OTP, Thử trên q1 đã có, Luồng q2 từ menu ba gạch

### Community 22 - "Q3Q4FlowTests"
Cohesion: 0.21
Nodes (3): build_q3_steps(), build_q4_steps(), Q3Q4FlowTests

### Community 23 - "change_us_flow.py"
Cohesion: 0.09
Nodes (59): confirmed_login_otp_nodes(), continue_number(), enter_otp(), finish_auto(), finish_create(), finish_login(), focus_otp(), focus_phone() (+51 more)

### Community 24 - "q7_state_machine.py"
Cohesion: 0.08
Nodes (25): screen(), _visible_edit_fields(), build_random_steps(), sign_in(), _menu(), _size(), ActionValidator, _already_reached_result() (+17 more)

### Community 25 - "Nghiên cứu và tích hợp Swarmote"
Cohesion: 0.40
Nodes (4): Hành vi có bằng chứng, Kiểm thử còn lại, Nghiên cứu và tích hợp Swarmote, Phần đã áp dụng

### Community 26 - "_read_nodes_once"
Cohesion: 0.18
Nodes (12): _read_hierarchy(), _read_login_sms_visual(), _read_nodes_once(), _read_visual_nodes(), _UiReadIncomplete, current(), _serve(), back_and_read_text() (+4 more)

### Community 30 - "pathlib"
Cohesion: 0.18
Nodes (6): default_path(), load_settings(), save_settings(), settings_path(), ProfileNotFound, SettingsTests

### Community 31 - "PROJECT_INDEX.md"
Cohesion: 0.18
Nodes (6): Quy trình Swarmote hiện tại, Bản đồ repository, q3 — b1–b3 và nối luồng chung, q4 — Giỏ hàng, Pets, Home and DIY, q5 — ba thẻ riêng và b4–b11 chung, q6 — Trang chủ, Giỏ hàng, menu và một thẻ

### Community 32 - "RandomPrefixTests"
Cohesion: 0.12
Nodes (4): RandomPrefixTests, adb(), adb(), adb()

### Community 33 - "ui_backend.py"
Cohesion: 0.13
Nodes (11): swarmote_adb_path(), swarmote_tunnel_owner(), _connect(), country_reverse_points(), country_scroll(), _failed(), read_tree(), ready() (+3 more)

### Community 34 - "ToolError"
Cohesion: 0.19
Nodes (11): _field_for_label(), fill_identifier(), fill_signup_form(), _nodes(), open_entry(), status(), _tap(), _type_into() (+3 more)

### Community 35 - "WebBrowseTests"
Cohesion: 0.12
Nodes (3): resume_web_index(), BrowserFixture, WebBrowseTests

### Community 36 - "_visible"
Cohesion: 0.12
Nodes (47): _bounds(), _text(), _visible(), _browse(), _menu_visible(), _person(), _post_done_person(), _action() (+39 more)

### Community 37 - "ProfileRegistry"
Cohesion: 0.18
Nodes (5): ProfileRegistry, absent(), ProfileRegistryTests, lookup(), broken()

### Community 38 - "build_web_reg_steps"
Cohesion: 0.21
Nodes (29): _national_phone(), _account(), _browse_wait(), build_web_reg_steps(), b1(), b2(), b2a(), b2b() (+21 more)

### Community 39 - "build_create_address_steps"
Cohesion: 0.24
Nodes (4): build_create_address_steps(), CreateAddressFlowTests, read(), node()

### Community 40 - "main"
Cohesion: 0.16
Nodes (9): main(), main(), Đợt tăng tốc và tự phục hồi b4–b11 ngày 13/11/2026, File dự án mà Graphify không phân tích trực tiếp, .gitignore, Launch Swarmote Tool.pyw, pyproject.toml, Ảnh PNG trong dự án (+1 more)

### Community 41 - "test_isolated_reader.py"
Cohesion: 0.24
Nodes (7): phone_reader(), PhoneReader, ReaderResponseError, fake_worker(), IsolationTests, duplicate(), production_worker_with_fake_android()

### Community 42 - "account_flow.py"
Cohesion: 0.08
Nodes (35): _at_or_after(), sign_in(), _country_nodes(), _CountryReadStop, _ensure_menu(), home_visible(), menu_layout(), _parse_ui_nodes() (+27 more)

### Community 43 - "web_reg_flow.py"
Cohesion: 0.34
Nodes (12): _address_bar(), _amazon_url(), _box(), _browse_body(), product_ready(), _catalogue_page(), _field(), _find() (+4 more)

### Community 44 - "FakeControl"
Cohesion: 0.13
Nodes (5): ParallelInstallTests, PhoneWindow, FakeControl, InstallTests, descendants()

### Community 45 - "run"
Cohesion: 0.18
Nodes (4): run(), run(), run(), run()

### Community 46 - "desktop_theme.py"
Cohesion: 0.11
Nodes (11): Button, Entry, FooterNote, HeaderWave, icon(), startup_geometry(), state_style(), status_title() (+3 more)

### Community 48 - "WebRegFlowTests"
Cohesion: 0.18
Nodes (7): AttemptDeadline, amazon_home(), name_page(), node(), otp_page(), phone_page(), WebRegFlowTests

### Community 49 - "cli.py"
Cohesion: 0.27
Nodes (4): CountryRecoveryTests, read(), wait(), node()

### Community 50 - "StatusCell"
Cohesion: 0.13
Nodes (3): StatusCell, TableText, Tooltip

### Community 51 - "b1–b11 Reliability and Latency Implementation Plan"
Cohesion: 0.18
Nodes (10): b1–b11 Reliability and Latency Implementation Plan, Completion Criteria, File Map, Global Constraints, Review Focus, Task 1: Measure current step latency and classify existing failures, Task 2: Define safe retry, reconcile, pause, and stop behavior, Task 3: Reduce redundant UI reads and unnecessary waits (+2 more)

### Community 52 - "vision.py"
Cohesion: 0.07
Nodes (19): _bounds(), _canonical_text(), _compact(), _engine(), _field_contents(), _field_is_blank(), _input_box(), _join_wrapped_categories() (+11 more)

### Community 53 - "Danh mục ảnh nằm trong dự án"
Cohesion: 0.18
Nodes (11): amazon_android/assets/icons/, amazon_android/assets/obsidian_prism.png, amazon_android/assets/swarmote_tool_square.png và swarmote_tool.ico, assets/ui_history/machine7_input_before.png, assets/ui_history/reset_check.png, assets/ui_history/ui-12.png, assets/ui_history/ui_palette_preview.png, assets/ui_history/ui-preview.png (+3 more)

### Community 54 - "build_random_steps"
Cohesion: 0.09
Nodes (7): build_random_steps(), finish_view(), B1–b3 xem menu ngẫu nhiên cho 12 máy — 14/11/2026, adb(), adb(), adb(), adb()

### Community 55 - "Amazon Android Tool — Giai đoạn A/B"
Cohesion: 0.29
Nodes (7): Amazon Android Tool — Giai đoạn A/B, Cài trên máy Windows mới, Dán nhiều proxy, Sử dụng, Trạng thái nghiệm thu, Yêu cầu, Điện thoại đám mây Swarmote

### Community 56 - "cli.py"
Cohesion: 0.27
Nodes (7): main(), parser(), report(), scan(), get_device(), print_json(), Store

### Community 57 - "open_home_menu"
Cohesion: 0.15
Nodes (9): _confirm_menu_fallback(), _menu_evidence(), MenuReadUnavailable, _nodes(), budget(), open_home_menu(), HomeMenuTests, Cập nhật luồng mẻ trước đó — 2026-11-13 (+1 more)

### Community 59 - "cli.py"
Cohesion: 0.28
Nodes (19): adb(), available_memory_mb(), check_play(), configure_avd(), connected_devices(), Device, device_avd_name(), device_resources() (+11 more)

### Community 60 - "Amazon trên Swarmote"
Cohesion: 0.33
Nodes (5): Amazon trên Swarmote, Người dùng và công việc, Nền tảng, Điều chưa xác minh, Định hướng ngôn ngữ nếu xây dựng lại — 23/11/2026

### Community 61 - "Biên bản kiểm tra thực tế — 2026-11-12"
Cohesion: 0.08
Nodes (25): b6 Country US +1 — 14/11/2026, B6 cuộn quốc gia và chọn lại — 13/11/2026, Biên bản kiểm tra thực tế — 2026-11-12, Cài và đo UiAutomator2 theo phê duyệt mới — 13/11/2026, Dừng riêng một máy — 14/11/2026, Focus ô nhập b4–b11 — 14/11/2026, Ghim taskbar — 13/11/2026, Giao diện sáng, dễ đọc — 2026-11-13 (+17 more)

### Community 62 - "build_reload_payment_steps"
Cohesion: 0.07
Nodes (13): phone_number(), _type_field(), build_reload_payment_steps(), FlowRecoveryTests, form(), node(), ReloadPaymentTests, adb() (+5 more)

### Community 63 - "Bộ cài chia sẻ Windows x64"
Cohesion: 0.50
Nodes (3): Bộ cài chia sẻ Windows x64, Dựng lại, Nguồn thành phần

### Community 64 - "CountryRecoveryTests"
Cohesion: 0.07
Nodes (14): animations_enabled(), SmoothScrollableFrame, Bố cục, Bố cục được áp dụng, Chữ và tiến độ, Giao diện vận hành, Hướng thị giác, Kiểm chứng và phạm vi (+6 more)

### Community 65 - "CloudBridgeTests"
Cohesion: 0.14
Nodes (4): cloud_serials(), CloudBridgeTests, adb(), Ẩn cửa sổ cmd khi gọi ADB — 2026-11-13

### Community 66 - "VERIFICATION.md"
Cohesion: 0.17
Nodes (10): Kết luận và tích hợp, Kết quả thực tế, So sánh bộ đọc trên q1 — 13/11/2026, Thành phần thiết bị, b1–b3 bắt buộc có ba cú bấm — 14/11/2026, b1–b3 ngẫu nhiên cho 12 máy — 14/11/2026, b1–b3 ngẫu nhiên trên 12 máy, không dùng OCR — 14/11/2026, b6 cuộn tới đáy rồi vuốt ngược — 14/11/2026 (+2 more)

### Community 68 - "run_batch"
Cohesion: 0.08
Nodes (21): _phone_preparation_lock(), _prepare_phone(), _prepare_phone_locked(), progress(), retry_preparation(), run_batch(), fill_slots(), manually_selected() (+13 more)

### Community 70 - "Proxy dự phòng trong RAM Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Proxy dự phòng trong RAM Implementation Plan, Review Focus, Task 1: Pool và dán dự phòng, Task 2: Cấp phát và vòng đời mẻ, Task 3: Bố cục hẹp và xác minh

### Community 71 - "PROJECT_HANDOFF.md"
Cohesion: 0.11
Nodes (17): visit(), b1–b3 ngẫu nhiên cho q1–q12 — 14/11/2026, B4–b11 chạy đồng thời và OCR — 14/11/2026, b6 US +1 còn mở sau bốn cú chạm — 14/11/2026, Bản thử State Machine q7 và b1–b3 mở mục con — 14/11/2026, Bỏ thời hạn tổng sau menu — 14/11/2026, Bổ sung đọc ảnh OCR và chạm trực tiếp dự phòng cho b26 khi uiautomator dump WebView lỗi — 19/11/2026, Cơ chế chụp ảnh OCR quét chữ ấn luôn cho toàn bộ b26–b31 — 19/11/2026 (+9 more)

### Community 73 - "_choose_tail_target"
Cohesion: 0.25
Nodes (4): _choose_tail_target(), _TailChoicesExhausted, choose(), choose()

### Community 74 - "ProfilesNavigationTests"
Cohesion: 0.06
Nodes (27): _activate_manager(), _create_profile_form(), _invoke(), _one(), _open_profiles(), ProfileCountryUnknown, ProfileCreateNotSubmitted, _proxy_test_country() (+19 more)

### Community 75 - "doctor"
Cohesion: 0.24
Nodes (12): app_data_dir(), avd_names(), create_avd(), doctor(), executable(), installed_image(), run(), sdk_root() (+4 more)

### Community 76 - "ToolError"
Cohesion: 0.08
Nodes (17): BatchItem, parse_proxy_line(), prepare_five(), lines(), _markdown_cell_text(), _proxy_rows(), _table_cells(), _url_from_cell() (+9 more)

### Community 77 - "arrange_on_open"
Cohesion: 0.13
Nodes (5): arrange_on_open(), _row_if_fits(), _sort_key(), _tiles(), PhoneWindowLayoutTests

### Community 78 - "Bàn giao dừng theo yêu cầu người dùng — 13/11/2026"
Cohesion: 0.29
Nodes (6): Bàn giao dừng theo yêu cầu người dùng — 13/11/2026, Bối cảnh đã hoàn tất trước lỗi hiện tại, Cách tiếp tục, Kiểm chứng gần nhất, Lỗi chính chưa xử lý xong, Yêu cầu mới nhất

### Community 79 - "._continue_profile"
Cohesion: 0.13
Nodes (5): parse_bulk_payload(), otp_token(), validate_otp_url(), Dán bảng Amazon có ghi chú thẻ live và URL OTP escaped — 14/11/2026, Trạng thái kiểm chứng và giới hạn

### Community 80 - "cloud_adb"
Cohesion: 0.14
Nodes (19): country(), _country_full_row(), _keyboard_visible(), _same_country_position(), _tap(), b2(), cloud_adb(), foreground() (+11 more)

### Community 81 - "ToolError"
Cohesion: 0.09
Nodes (12): _profile_checkbox(), _select_profile_rows(), _selected_profile_names(), start_profile(), start_profiles_together(), _wait_for_selected(), BatchStartTests, checkbox() (+4 more)

### Community 83 - "RunJob"
Cohesion: 0.09
Nodes (11): _automatic_resume_slots(), AccountData, RunJob, AppSettings, DesktopResumeTests, apartment_type(), PreparationThreadsTests, run() (+3 more)

### Community 84 - "OTP_DESIGN.md"
Cohesion: 0.12
Nodes (15): set_tk_icon(), B6 danh sách quốc gia vẫn mở sau khi chọn — 13/11/2026, Bàn giao trạng thái dự án — 13/11/2026, Bản chính boom4may và bản dự phòng — 14/11/2026, Bộ cài offline chia sẻ — 14/11/2026, Cài đặt máy mới, Dừng riêng máy đang chọn — 14/11/2026, q3/q4 đã nối b1–b3 và thử đồng thời bốn luồng — 13/11/2026 (+7 more)

### Community 85 - "ExtendedRecoveryTests"
Cohesion: 0.18
Nodes (6): ExtendedRecoveryTests, fail(), read(), read(), read(), menu()

### Community 87 - "RegistrationState"
Cohesion: 0.10
Nodes (3): RegistrationState, build_tail_steps(), RandomPrefixTests

### Community 90 - "OTP_DESIGN.md"
Cohesion: 0.50
Nodes (3): Nối vào bước tạo tài khoản sau khi xác minh màn hình Amazon, Thiết kế OTP cho từng Profile, Đã chuẩn bị

### Community 92 - "GRAPH_AUDIT.md"
Cohesion: 0.67
Nodes (3): Cách kiểm tra sau mỗi sửa đổi, Giới hạn đã xác nhận, Kiểm tra độ phủ Graphify — cập nhật 26/11/2026

### Community 93 - "._apply_bulk_text"
Cohesion: 0.11
Nodes (8): 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Thiết kế yêu cầu, Điều kiện dừng

### Community 94 - "create_profile"
Cohesion: 0.12
Nodes (11): emit(), _profile_row_status(), ProfileLookupError, 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi (+3 more)

### Community 95 - "build_post_auth_steps"
Cohesion: 0.14
Nodes (13): Hướng dẫn khi tiếp tục dự án, build_post_auth_steps(), Nhận diện giao diện lúc chạy, Nhập liệu và lỗi, Quy tắc tự động hóa sau menu ba gạch, Trạng thái hiện tại của dự án, Từng máy độc lập, Một quy luật để sửa mã về sau — 20/11/2026 (+5 more)

### Community 96 - "core.py"
Cohesion: 0.18
Nodes (12): main(), check_runtime(), main(), verify(), _app_installed(), _app_paths(), _check_external_apps(), _install_python_dependencies() (+4 more)

### Community 97 - "_proxy_postal_prefix"
Cohesion: 0.48
Nodes (3): _proxy_postal_prefix(), controls(), ProxyPostalPrefixTests

### Community 98 - "Web browsing before Sign in Implementation Plan"
Cohesion: 0.29
Nodes (6): Execution record — 29/11/2026, Global Constraints, Review Focus, Task 1: Browse state, actions and reconciliation, Task 2: Documentation and graph, Web browsing before Sign in Implementation Plan

### Community 103 - "_visual_form_button"
Cohesion: 0.47
Nodes (4): _ActionNotResolved, _visual_form_button(), _yellow_form_button(), Dự phòng dùng chung khi chạy song song — 14/11/2026

### Community 104 - "CloudPhone"
Cohesion: 0.07
Nodes (14): resume_common_index(), CloudPhone, package_path(), probe(), prop(), reported_installer(), reconcile(), route() (+6 more)

## Knowledge Gaps
- **1 isolated node(s):** `amazon-android-tool`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 633 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `random_prefix.py`, `Q1FlowTests`, `BulkInputTests`, `ProxyConfig`, `open_adb_shell`, `RunnerTests`, `PostMenuStep`, `otp.py`, `build_create_address_detail_steps`, `account_flow.py`, `StopResetTests`, `MarketplaceFlowTests`, `ensure_manager_ready`, `change_us_flow.py`, `q7_state_machine.py`, `_read_nodes_once`, `._refresh_devices`, `cloud_screenshot`, `pathlib`, `RandomPrefixTests`, `ui_backend.py`, `ToolError`, `_visible`, `ProfileRegistry`, `build_web_reg_steps`, `build_create_address_steps`, `test_isolated_reader.py`, `account_flow.py`, `web_reg_flow.py`, `_find_scrolling`, `WebRegFlowTests`, `cli.py`, `vision.py`, `build_random_steps`, `cli.py`, `open_home_menu`, `cli.py`, `build_reload_payment_steps`, `CloudBridgeTests`, `type_characters`, `run_batch`, `ChangeUsFlowTests`, `PROJECT_HANDOFF.md`, `.test_b10_stalled_whatsapp_pauses_only_affected_phone`, `_choose_tail_target`, `ProfilesNavigationTests`, `doctor`, `._continue_profile`, `cloud_adb`, `ToolError`, `ParallelNavigationRegressionTests`, `RunJob`, `ExtendedRecoveryTests`, `RegistrationState`, `_ScreenWaitExpired`, `._apply_bulk_text`, `create_profile`, `.test_b11_taps_otp_field_even_when_provider_read_fails`, `_visual_form_button`, `CloudPhone`?**
  _High betweenness centrality (0.307) - this node is a cross-community bridge._
- **Are the 69 inferred relationships involving `ToolError` (e.g. with `_read_nodes_once()` and `_resume_address_payment_index()`) actually correct?**
  _`ToolError` has 69 INFERRED edges - model-reasoned connections that need verification._
- **What connects `amazon-android-tool` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `random_prefix.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05789235639981909 - nodes in this community are weakly interconnected._
- **Why does `CloudPhone` connect `CloudPhone` to `random_prefix.py`, `Q1FlowTests`, `.test_tail_child_waits_after_swipe_even_when_page_read_is_slow`, `open_adb_shell`, `PostMenuStep`, `build_create_address_detail_steps`, `account_flow.py`, `MarketplaceFlowTests`, `settings`, `Q3Q4FlowTests`, `change_us_flow.py`, `q7_state_machine.py`, `_read_nodes_once`, `._refresh_devices`, `cloud_screenshot`, `RandomPrefixTests`, `ui_backend.py`, `ToolError`, `WebBrowseTests`, `build_create_address_steps`, `test_isolated_reader.py`, `account_flow.py`, `web_reg_flow.py`, `_find_scrolling`, `WebRegFlowTests`, `cli.py`, `build_random_steps`, `cli.py`, `open_home_menu`, `build_reload_payment_steps`, `CloudBridgeTests`, `type_characters`, `run_batch`, `ChangeUsFlowTests`, `.test_b10_stalled_whatsapp_pauses_only_affected_phone`, `ToolError`, `._continue_profile`, `cloud_adb`, `ParallelNavigationRegressionTests`, `RunJob`, `ExtendedRecoveryTests`, `.test_country_text_backup_runs_only_after_existing_scroll_attempts_are_exhausted`, `RegistrationState`, `.test_both_modes_and_all_slots_share_one_continuation_extension_point`, `build_post_auth_steps`, `_visual_form_button`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 60 inferred relationships involving `AttemptDeadline` (e.g. with `build_common_steps()` and `_country_full_row()`) actually correct?**
  _`AttemptDeadline` has 60 INFERRED edges - model-reasoned connections that need verification._
- **Should `Q1FlowTests` be split into smaller, more focused modules?**
  _Cohesion score 0.0822746521476104 - nodes in this community are weakly interconnected._