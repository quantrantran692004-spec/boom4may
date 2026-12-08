# Graph Report - boom4may  (2026-12-08)

## Corpus Check
- 179 files · ~251,689 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 2, .bat 2, .pyw 1)

## Summary
- 3346 nodes · 12314 edges · 130 communities (105 shown, 25 thin omitted)
- Extraction: 86% EXTRACTED · 14% INFERRED · 0% AMBIGUOUS · INFERRED: 1703 edges (avg confidence: 0.9)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `94eb1d73`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- adb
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
- test_web_reg_flow.py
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
- ProxyConfig
- _find_scrolling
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
- VisionFieldTests
- arrange_on_open
- time
- RunJob
- CloudBridgeTests
- Amazon trên Swarmote
- build_post_auth_steps
- build_reload_payment_steps
- Bộ cài chia sẻ Windows x64
- IncrementalBatchTests
- q7_state_machine.py
- VERIFICATION.md
- ._select
- 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng
- _edit_field
- .test_b10_stalled_whatsapp_pauses_only_affected_phone
- parse_column
- SafetyTests
- ToolError
- ProfilesNavigationTests
- core.py
- build_web_reg_steps
- swarmote_desktop.py
- test_resume_state.py
- Web Address b10–b17 Implementation Plan
- _read_hierarchy
- Amazon Android Tool — Giai đoạn A/B
- cloud_adb
- PROJECT_HANDOFF.md
- settings.py
- ._run
- main
- subprocess
- MachineCell
- .test_morelogin_without_account_waits_and_can_continue_after_pasting
- Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy
- Biên bản kiểm tra thực tế — 2026-11-12
- Phone
- CloudPhone
- MoreLoginRandomTests
- two_fa_setup_flow.py
- prepare.py
- _proxy_postal_prefix
- Web browsing before Sign in Implementation Plan
- two_fa.py
- desktop.py
- Web b9a Distinct Products Implementation Plan
- Giai đoạn 2 — bản thử State Machine riêng q7
- RegistrationState
- run_batch
- build_q1_steps
- _CombinedStop
- _choose_tail_target
- Bàn giao dừng theo yêu cầu người dùng — 13/11/2026
- NamePasswordFallbackTests
- Tasks
- Reg bằng web b10–b17: thêm địa chỉ theo chữ đang hiện
- Điều hướng hai dạng menu ba gạch
- Kiểm tra độ phủ Graphify — cập nhật 29/11/2026
- ParallelOcrTests
- PhoneWindowLayoutTests
- TwoFASetupPending
- _otp_uri_secret
- .__init__
- b9a
- _tiles
- q5_flow.py
- .test_slow_external_lookup_does_not_block_gui_registry_reads
- PLAN.md
- PreparationProgressTests
- PostMenuStep
- OTP_DESIGN.md
- re

## God Nodes (most connected - your core abstractions)
1. `ToolError` - 479 edges
2. `CloudPhone` - 354 edges
3. `AttemptDeadline` - 353 edges
4. `RegistrationState` - 295 edges
5. `RunJob` - 268 edges
6. `Window` - 163 edges
7. `PostMenuStep` - 142 edges
8. `PostMenuSession` - 132 edges
9. `build_common_steps()` - 128 edges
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

## Communities (130 total, 25 thin omitted)

### Community 0 - "adb"
Cohesion: 0.07
Nodes (7): browse(), adb(), read(), tap(), adb(), wait(), tap()

### Community 1 - "FlowRecoveryTests"
Cohesion: 0.12
Nodes (7): enter_otp(), _type_field(), _type_name_field(), _UiReadIncomplete, fail(), FlowRecoveryTests, form()

### Community 2 - "marketplace_flow.py"
Cohesion: 0.13
Nodes (29): _read_visual_nodes(), _resume_marketplace_index(), _text(), _person(), run_batch_morelogin(), build_marketplace_steps(), run(), account_target() (+21 more)

### Community 3 - "Window"
Cohesion: 0.10
Nodes (3): Window, waiting_morelogin(), Các bước

### Community 4 - "Proxy dự phòng trong RAM Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Proxy dự phòng trong RAM Implementation Plan, Review Focus, Task 1: Pool và dán dự phòng, Task 2: Cấp phát và vòng đời mẻ, Task 3: Bố cục hẹp và xác minh

### Community 5 - "build_change_us_steps"
Cohesion: 0.11
Nodes (52): focus_otp(), focus_phone(), _button(), _check_summary(), _field(), _form_action(), _has(), _national_phone() (+44 more)

### Community 6 - "RunnerTests"
Cohesion: 0.07
Nodes (12): RunnerTests, create(), resume(), create(), failed_start(), resume(), run(), run() (+4 more)

### Community 7 - "AttemptDeadline"
Cohesion: 0.07
Nodes (17): _MoreLoginB7ReadStop, PostMenuSession, at_create_b13(), pause_if_requested(), Công tắc dừng trước b13 của luồng Tạo, Công việc, unresolved(), PostMenuTests (+9 more)

### Community 8 - "otp.py"
Cohesion: 0.09
Nodes (10): browser_launch_options(), extract_otp(), _NoRedirect, read_otp(), _read_otp_in_browser(), _same_otp_page(), _sms_host(), wait_for_new_otp() (+2 more)

### Community 9 - "AddressDetailTests"
Cohesion: 0.10
Nodes (7): build_create_address_detail_steps(), AddressDetailTests, read(), adb(), tap(), read(), item()

### Community 10 - "create_profile"
Cohesion: 0.08
Nodes (20): 003 — Một quy trình hai pha với trạng thái, dừng và tiếp tục thật, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Quy trình đích, Rủi ro và bảo trì, Điều kiện dừng (+12 more)

### Community 11 - "Danh mục từng bước đã biết — 13/11/2026"
Cohesion: 0.06
Nodes (36): B1–B3 hiện hành — Ba lượt ngẫu nhiên q1–q12, Bản thử q7 State Machine — 14/11/2026, Chung b10 — Chuyển WhatsApp sang SMS, Chung b11 — Lấy và gõ OTP SMS, Chung b11a — Chạm ô OTP trên màn SMS, Chung b11b — Xác minh đăng nhập hoặc bấm Create của luồng tạo, Chung b4 — Sign In từ menu, Chung b4a — Chạm ô SĐT (+28 more)

### Community 14 - "screen"
Cohesion: 0.09
Nodes (45): _at_or_after(), confirmed_login_otp_nodes(), finish_auto(), finish_create(), finish_login(), phone_number(), proceed(), read_sms_form() (+37 more)

### Community 16 - "Ảnh hướng dẫn q1/q2 và menu chung lưu cục bộ"
Cohesion: 0.07
Nodes (29): 14 ảnh menu chung b1–b3 ngẫu nhiên — 14/11/2026, B16–b22 chung — Đổi marketplace sang United States (18/11/2026), B32–b39 — Reload Balance, thêm thẻ và địa chỉ thanh toán (21/11/2026), B6 — Hai ảnh đính kèm mới ngày 13/11/2026, Menu chung ảnh 01 — Danh sách chữ, Menu chung ảnh 02 — App Store bên phải sau khi Amazon mở, q1 b6 — US +1 hiện nhưng chạm không đóng hộp, 14/11/2026, q1 ảnh 01 — Menu và ba thẻ (+21 more)

### Community 17 - "settings"
Cohesion: 0.08
Nodes (10): adb(), read(), tap(), read(), read(), read(), read(), back() (+2 more)

### Community 18 - "ProfileRegistry"
Cohesion: 0.13
Nodes (7): ProfileRegistry, retry_preparation(), ProfileNotFound, absent(), ProfileRegistryTests, lookup(), broken()

### Community 19 - "build_steps"
Cohesion: 0.18
Nodes (4): build_steps(), node(), SwarmoteTwoFARecoveryTests, read()

### Community 21 - ".test_only_confirmed_target_names_are_selected_for_one_start_command"
Cohesion: 0.11
Nodes (6): BatchStartTests, checkbox(), toggle(), descendants(), FakeBox, FakeButton

### Community 22 - "MarketplaceFlowTests"
Cohesion: 0.11
Nodes (12): MarketplaceFlowTests, read(), read(), pause(), read(), read(), tap_action(), read() (+4 more)

### Community 24 - "UiBackendTests"
Cohesion: 0.08
Nodes (18): swarmote_tunnel_owner(), phone_reader(), PhoneReader, ReaderResponseError, _serve(), _connect(), country_reverse_points(), country_scroll() (+10 more)

### Community 25 - "Nghiên cứu và tích hợp Swarmote"
Cohesion: 0.40
Nodes (4): Hành vi có bằng chứng, Kiểm thử còn lại, Nghiên cứu và tích hợp Swarmote, Phần đã áp dụng

### Community 26 - "CreateState"
Cohesion: 0.19
Nodes (5): progress(), watch_viewer(), create_cloud_phone(), CreateState, MoreLoginCreateTests

### Community 27 - "change_us_flow.py"
Cohesion: 0.09
Nodes (5): resume_web_index(), AddressBrowser, WebAddressTests, timeout_after_back(), timeout_after_tap()

### Community 28 - "AttemptDeadline"
Cohesion: 0.10
Nodes (5): AttemptDeadline, ChangeUsFlowTests, pause(), node(), MenuReturnTests

### Community 29 - "test_web_reg_flow.py"
Cohesion: 0.20
Nodes (20): _clear_name_input(), _same_name(), type_characters(), _account(), b1(), b2(), b4(), b5() (+12 more)

### Community 30 - "build_random_steps"
Cohesion: 0.11
Nodes (3): PostCreateBrowser, WebPostCreateTests, claim()

### Community 31 - "PROJECT_INDEX.md"
Cohesion: 0.17
Nodes (8): Bản đồ repository, Luồng q1 từ menu ba gạch tới nhập OTP, Thử trên q1 đã có, Luồng q2 từ menu ba gạch, q3 — b1–b3 và nối luồng chung, q4 — Giỏ hàng, Pets, Home and DIY, q5 — ba thẻ riêng và b4–b11 chung, q6 — Trang chủ, Giỏ hàng, menu và một thẻ

### Community 32 - "build_random_steps"
Cohesion: 0.11
Nodes (4): RandomPrefixTests, adb(), adb(), adb()

### Community 33 - "build_common_steps"
Cohesion: 0.08
Nodes (4): build_common_steps(), node(), Q1FlowTests, provider_read()

### Community 34 - "Bàn giao trạng thái dự án — 13/11/2026"
Cohesion: 0.11
Nodes (13): B6 danh sách quốc gia vẫn mở sau khi chọn — 13/11/2026, Bàn giao trạng thái dự án — 13/11/2026, Bản chính boom4may và bản dự phòng — 14/11/2026, Bộ cài offline chia sẻ — 14/11/2026, Cài đặt máy mới, Dừng riêng máy đang chọn — 14/11/2026, q3/q4 đã nối b1–b3 và thử đồng thời bốn luồng — 13/11/2026, q5 b1–b3 riêng, b4–b11 chung — 14/11/2026 (+5 more)

### Community 35 - "install_amazon"
Cohesion: 0.13
Nodes (5): ParallelInstallTests, PhoneWindow, FakeControl, InstallTests, descendants()

### Community 36 - "_visible"
Cohesion: 0.11
Nodes (33): _bounds(), _country_row_near_header(), _name_field(), _resume_address_payment_index(), _type_optional_password(), _visible(), _action(), _address_form() (+25 more)

### Community 37 - "._refresh_devices"
Cohesion: 0.11
Nodes (6): validate_card(), otp_token(), validate_otp_url(), Dán bảng Amazon có ghi chú thẻ live và URL OTP escaped — 14/11/2026, Trạng thái kiểm chứng và giới hạn, descendants()

### Community 38 - "ProxyConfig"
Cohesion: 0.15
Nodes (7): proxy_key(), ProxyReserve, ProfileCountryUnknown, proxy(), ProxyReserveTests, create(), create()

### Community 39 - "BatchDraft"
Cohesion: 0.11
Nodes (3): BatchDraft, BatchDraftTests, Value

### Community 40 - "SmoothScrollableFrame"
Cohesion: 0.08
Nodes (14): animations_enabled(), SmoothScrollableFrame, Bố cục, Bố cục được áp dụng, Chữ và tiến độ, Giao diện vận hành, Hướng thị giác, Kiểm chứng và phạm vi (+6 more)

### Community 41 - "list_cloud_phones"
Cohesion: 0.11
Nodes (14): worker(), list_cloud_phones(), MoreLoginError, check_socks5(), _matching_existing_phone(), _post(), _read_exact(), CloudWindow (+6 more)

### Community 42 - "account_flow.py"
Cohesion: 0.10
Nodes (23): _ActionNotResolved, continue_number(), country(), name(), _country_full_row(), _country_nodes(), _CountryReadStop, _keyboard_in_nodes() (+15 more)

### Community 43 - "ProxyConfig"
Cohesion: 0.07
Nodes (17): BatchItem, parse_proxy_line(), prepare_five(), BulkRecord, extract_valid_proxies(), lines(), _markdown_cell_text(), parse_bulk_payload() (+9 more)

### Community 45 - "vision.py"
Cohesion: 0.11
Nodes (12): _bounds(), _canonical_text(), _compact(), _engine(), _field_contents(), _field_is_blank(), _join_wrapped_categories(), _normalize() (+4 more)

### Community 47 - "._build_main"
Cohesion: 0.08
Nodes (10): Button, Entry, FooterNote, HeaderWave, icon(), StatusCell, TableText, Tooltip (+2 more)

### Community 48 - "route_list_menu"
Cohesion: 0.11
Nodes (7): WebLoginFlowTests, amazon_home(), name_page(), node(), otp_page(), phone_page(), WebRegFlowTests

### Community 49 - "CountryRecoveryTests"
Cohesion: 0.27
Nodes (4): CountryRecoveryTests, read(), wait(), node()

### Community 50 - "Q3Q4FlowTests"
Cohesion: 0.18
Nodes (3): build_q3_steps(), build_q4_steps(), Q3Q4FlowTests

### Community 51 - "b1–b11 Reliability and Latency Implementation Plan"
Cohesion: 0.18
Nodes (10): b1–b11 Reliability and Latency Implementation Plan, Completion Criteria, File Map, Global Constraints, Review Focus, Task 1: Measure current step latency and classify existing failures, Task 2: Define safe retry, reconcile, pause, and stop behavior, Task 3: Reduce redundant UI reads and unnecessary waits (+2 more)

### Community 52 - "build_create_address_steps"
Cohesion: 0.20
Nodes (4): build_create_address_steps(), CreateAddressFlowTests, read(), node()

### Community 53 - "Danh mục ảnh nằm trong dự án"
Cohesion: 0.18
Nodes (11): amazon_android/assets/icons/, amazon_android/assets/obsidian_prism.png, amazon_android/assets/swarmote_tool_square.png và swarmote_tool.ico, assets/ui_history/machine7_input_before.png, assets/ui_history/reset_check.png, assets/ui_history/ui-12.png, assets/ui_history/ui_palette_preview.png, assets/ui_history/ui-preview.png (+3 more)

### Community 54 - "MoreLoginRegistrationTests"
Cohesion: 0.14
Nodes (3): _ScreenWaitExpired, MoreLoginRegistrationTests, node()

### Community 55 - "VisionFieldTests"
Cohesion: 0.20
Nodes (4): _input_box(), _single_input_border(), detection(), VisionFieldTests

### Community 56 - "arrange_on_open"
Cohesion: 0.24
Nodes (3): arrange_on_open(), _row_if_fits(), _sort_key()

### Community 57 - "time"
Cohesion: 0.10
Nodes (12): _confirm_menu_fallback(), _menu_evidence(), MenuReadUnavailable, _nodes(), budget(), _notification_allow_button(), open_home_menu(), _tap() (+4 more)

### Community 58 - "RunJob"
Cohesion: 0.10
Nodes (6): RunJob, AppSettings, DesktopResumeTests, MoreLoginIntegrationTests, Q2FlowTests, Q6FlowTests

### Community 59 - "CloudBridgeTests"
Cohesion: 0.14
Nodes (5): amazon_is_foreground(), cloud_serials(), CloudBridgeTests, adb(), Ẩn cửa sổ cmd khi gọi ADB — 2026-11-13

### Community 60 - "Amazon trên Swarmote"
Cohesion: 0.33
Nodes (5): Amazon trên Swarmote, Người dùng và công việc, Nền tảng, Điều chưa xác minh, Định hướng ngôn ngữ nếu xây dựng lại — 23/11/2026

### Community 61 - "build_post_auth_steps"
Cohesion: 0.13
Nodes (13): Hướng dẫn khi tiếp tục dự án, build_post_auth_steps(), Nhận diện giao diện lúc chạy, Nhập liệu và lỗi, Quy tắc tự động hóa sau menu ba gạch, Trạng thái hiện tại của dự án, Từng máy độc lập, Một quy luật để sửa mã về sau — 20/11/2026 (+5 more)

### Community 62 - "build_reload_payment_steps"
Cohesion: 0.10
Nodes (14): build_reload_payment_steps(), node(), ReloadPaymentTests, adb(), wait(), read(), read(), read() (+6 more)

### Community 63 - "Bộ cài chia sẻ Windows x64"
Cohesion: 0.50
Nodes (3): Dựng lại, Nguồn thành phần, ZIP chạy độc lập trên Windows x64

### Community 65 - "q7_state_machine.py"
Cohesion: 0.09
Nodes (15): ActionValidator, _already_reached_result(), build_q7_pilot_steps(), _past_known_step(), ResultVerifier, StateDeadline, StateDetector, StateMachineStop (+7 more)

### Community 66 - "VERIFICATION.md"
Cohesion: 0.17
Nodes (10): Kết luận và tích hợp, Kết quả thực tế, So sánh bộ đọc trên q1 — 13/11/2026, Thành phần thiết bị, b1–b3 bắt buộc có ba cú bấm — 14/11/2026, b1–b3 ngẫu nhiên cho 12 máy — 14/11/2026, b1–b3 ngẫu nhiên trên 12 máy, không dùng OCR — 14/11/2026, b6 cuộn tới đáy rồi vuốt ngược — 14/11/2026 (+2 more)

### Community 67 - "._select"
Cohesion: 0.15
Nodes (6): state_style(), status_title(), Ô Amazon riêng Máy 1–12 dễ thấy hơn — 14/11/2026, __init__(), __init__(), __init__()

### Community 68 - "001 — Tách dữ liệu từng mẻ và đối chiếu số hàng"
Cohesion: 0.29
Nodes (7): 001 — Tách dữ liệu từng mẻ và đối chiếu số hàng, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Thiết kế yêu cầu, Điều kiện dừng

### Community 69 - "_edit_field"
Cohesion: 0.21
Nodes (7): _edit_field(), _morelogin_reader(), _read(), _read_hierarchy(), _read_text(), MoreLoginTwoFATests, node()

### Community 73 - "ToolError"
Cohesion: 0.14
Nodes (15): require_online(), ToolError, _field_for_label(), fill_identifier(), fill_signup_form(), _nodes(), open_entry(), _tap() (+7 more)

### Community 74 - "ProfilesNavigationTests"
Cohesion: 0.07
Nodes (15): close_prior_profile_form(), _open_profiles(), control(), ProfilesNavigationTests, descendants(), descendants(), invoke(), descendants() (+7 more)

### Community 75 - "core.py"
Cohesion: 0.10
Nodes (43): main(), parser(), report(), open_amazon(), probe(), scan(), adb(), app_data_dir() (+35 more)

### Community 76 - "build_web_reg_steps"
Cohesion: 0.17
Nodes (22): _new_prefix(), reconcile(), _browse_wait(), build_web_reg_steps(), b10(), b14(), b15(), b16() (+14 more)

### Community 77 - "swarmote_desktop.py"
Cohesion: 0.05
Nodes (53): package_path(), ready_for_home_menu(), _activate_manager(), _check_stop(), _close_prior_profile_form(), collapse_apps_panel(), collapse_terminal_panel(), _create_profile_form() (+45 more)

### Community 78 - "test_resume_state.py"
Cohesion: 0.12
Nodes (7): _prepare_phone(), apartment_type(), PreparationThreadsTests, run(), install(), install(), on_worker()

### Community 79 - "Web Address b10–b17 Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Review Focus, Task 1: Selector và trạng thái Browser địa chỉ, Task 2: Nối bước và Tiếp tục, Task 3: Bàn giao và kiểm tra, Web Address b10–b17 Implementation Plan

### Community 81 - "Amazon Android Tool — Giai đoạn A/B"
Cohesion: 0.29
Nodes (7): Amazon Android Tool — Giai đoạn A/B, Cài trên máy Windows mới, Dán nhiều proxy, Sử dụng, Trạng thái nghiệm thu, Yêu cầu, Điện thoại đám mây Swarmote

### Community 82 - "cloud_adb"
Cohesion: 0.07
Nodes (40): _read_hierarchy(), _scroll_up(), scroll_view(), wait_until(), cloud_adb(), foreground(), RecoverableStepError, build_random_steps() (+32 more)

### Community 83 - "PROJECT_HANDOFF.md"
Cohesion: 0.11
Nodes (18): visit(), b1–b3 ngẫu nhiên cho q1–q12 — 14/11/2026, B4–b11 chạy đồng thời và OCR — 14/11/2026, b6 US +1 còn mở sau bốn cú chạm — 14/11/2026, Bản thử State Machine q7 và b1–b3 mở mục con — 14/11/2026, Bỏ thời hạn tổng sau menu — 14/11/2026, Bổ sung đọc ảnh OCR và chạm trực tiếp dự phòng cho b26 khi uiautomator dump WebView lỗi — 19/11/2026, Cơ chế chụp ảnh OCR quét chữ ấn luôn cho toàn bộ b26–b31 — 19/11/2026 (+10 more)

### Community 84 - "settings.py"
Cohesion: 0.25
Nodes (5): default_path(), load_settings(), save_settings(), settings_path(), SettingsTests

### Community 85 - "._run"
Cohesion: 0.15
Nodes (9): emit(), 002 — Gán qN duy nhất và không dùng nhầm proxy của Profile cũ, Các bước, Kiểm tra bắt buộc, Mục tiêu và bằng chứng, Phạm vi, Rủi ro và bảo trì, Thiết kế yêu cầu (+1 more)

### Community 86 - "main"
Cohesion: 0.15
Nodes (9): main(), main(), Đợt tăng tốc và tự phục hồi b4–b11 ngày 13/11/2026, File dự án mà Graphify không phân tích trực tiếp, .gitignore, Launch Swarmote Tool.pyw, pyproject.toml, Ảnh PNG trong dự án (+1 more)

### Community 87 - "subprocess"
Cohesion: 0.18
Nodes (12): main(), check_runtime(), main(), verify(), _app_installed(), _app_paths(), _check_external_apps(), _install_python_dependencies() (+4 more)

### Community 89 - ".test_morelogin_without_account_waits_and_can_continue_after_pasting"
Cohesion: 0.22
Nodes (6): __init__(), __init__(), __init__(), __init__(), __init__(), __init__()

### Community 90 - "Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy"
Cohesion: 0.40
Nodes (4): Giới hạn kiểm chứng, Hành vi, Phương án, Reg bằng web b9a: xem sản phẩm khác nhau trên 12 máy

### Community 91 - "Biên bản kiểm tra thực tế — 2026-11-12"
Cohesion: 0.07
Nodes (27): b6 Country US +1 — 14/11/2026, B6 cuộn quốc gia và chọn lại — 13/11/2026, Biên bản kiểm tra thực tế — 2026-11-12, Cài và đo UiAutomator2 theo phê duyệt mới — 13/11/2026, Cập nhật luồng mẻ trước đó — 2026-11-13, Dừng riêng một máy — 14/11/2026, Focus ô nhập b4–b11 — 14/11/2026, Ghim taskbar — 13/11/2026 (+19 more)

### Community 92 - "Phone"
Cohesion: 0.38
Nodes (4): Phone, StartCoordinator, MoreLoginStartTests, ready()

### Community 93 - "CloudPhone"
Cohesion: 0.08
Nodes (14): CloudPhone, prop(), AccountData, build_two_fa_setup_steps(), _scroll_to_authenticator(), _scroll_to_top(), _type_totp_digits(), _wait_target() (+6 more)

### Community 94 - "MoreLoginRandomTests"
Cohesion: 0.18
Nodes (3): MoreLoginRandomTests, read(), wait()

### Community 95 - "two_fa_setup_flow.py"
Cohesion: 0.11
Nodes (29): cloud_screenshot(), _scroll(), _account_tab(), _size(), _browse_tab(), _browsing_history(), run(), _checkbox() (+21 more)

### Community 96 - "prepare.py"
Cohesion: 0.09
Nodes (15): swarmote_adb_path(), close_all(), _adb_command(), close_bridge(), connect_adb(), ensure_amazon_installed(), _grant_amazon_notifications(), LocalAdbBridge (+7 more)

### Community 97 - "_proxy_postal_prefix"
Cohesion: 0.48
Nodes (3): _proxy_postal_prefix(), controls(), ProxyPostalPrefixTests

### Community 98 - "Web browsing before Sign in Implementation Plan"
Cohesion: 0.29
Nodes (6): Execution record — 29/11/2026, Global Constraints, Review Focus, Task 1: Browse state, actions and reconciliation, Task 2: Documentation and graph, Web browsing before Sign in Implementation Plan

### Community 100 - "desktop.py"
Cohesion: 0.12
Nodes (5): _automatic_resume_slots(), startup_geometry(), show_phone_window_async(), DesktopLayoutTests, descendants()

### Community 101 - "Web b9a Distinct Products Implementation Plan"
Cohesion: 0.29
Nodes (6): Global Constraints, Review Focus, Task 1: State, reservation and live page guards, Task 2: B9a and resume, Task 3: Bàn giao và đồng bộ, Web b9a Distinct Products Implementation Plan

### Community 102 - "Giai đoạn 2 — bản thử State Machine riêng q7"
Cohesion: 0.40
Nodes (5): Cách thử bản pilot cũ (không áp dụng cho factory hiện hành), Giai đoạn 2 — bản thử State Machine riêng q7, Giới hạn, Phạm vi và quan hệ với luồng cũ, Sơ đồ

### Community 103 - "RegistrationState"
Cohesion: 0.05
Nodes (12): RegistrationState, build_random_steps(), finish_view(), build_tail_steps(), open_menu(), view(), B1–b3 xem menu ngẫu nhiên cho 12 máy — 14/11/2026, Q5FlowTests (+4 more)

### Community 104 - "run_batch"
Cohesion: 0.08
Nodes (22): _phone_preparation_lock(), _prepare_phone_locked(), progress(), stop_here(), run_batch(), fill_slots(), manually_selected(), refresh_slots() (+14 more)

### Community 108 - "_choose_tail_target"
Cohesion: 0.25
Nodes (4): _choose_tail_target(), _TailChoicesExhausted, choose(), choose()

### Community 109 - "Bàn giao dừng theo yêu cầu người dùng — 13/11/2026"
Cohesion: 0.25
Nodes (7): Bàn giao dừng theo yêu cầu người dùng — 13/11/2026, Bằng chứng trực tiếp đã có, Bối cảnh đã hoàn tất trước lỗi hiện tại, Cách tiếp tục, Kiểm chứng gần nhất, Lỗi chính chưa xử lý xong, Yêu cầu mới nhất

### Community 110 - "NamePasswordFallbackTests"
Cohesion: 0.36
Nodes (3): form(), NamePasswordFallbackTests, node()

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

### Community 115 - "ParallelOcrTests"
Cohesion: 0.29
Nodes (3): ParallelOcrTests, engine(), read()

### Community 117 - "TwoFASetupPending"
Cohesion: 0.40
Nodes (3): build_login_two_fa_checkpoint(), wait_for_login_guidance(), TwoFASetupPending

### Community 120 - ".__init__"
Cohesion: 0.14
Nodes (9): save(), create_shortcut(), relaunch_command(), runtime(), set_process_identity(), set_tk_icon(), set_window_identity(), Sửa shortcut ghim mở nhầm IDLE — 13/11/2026 (+1 more)

### Community 121 - "b9a"
Cohesion: 0.18
Nodes (26): _address_bar(), _amazon_url(), _blocking_overlay(), _box(), _browse_body(), b2b(), product_ready(), b9a() (+18 more)

### Community 127 - "PostMenuStep"
Cohesion: 0.10
Nodes (5): resume_common_index(), PostMenuStep, ResumeRegistrationStateTests, factory(), factory()

### Community 128 - "OTP_DESIGN.md"
Cohesion: 0.50
Nodes (3): Nối vào bước tạo tài khoản sau khi xác minh màn hình Amazon, Thiết kế OTP cho từng Profile, Đã chuẩn bị

### Community 133 - "re"
Cohesion: 0.11
Nodes (19): _account_icon_from_image(), reported_installer(), _street_has_address(), _read_text_region(), _add_button(), _adopt_visible_card_fields(), step(), _card_option() (+11 more)

## Knowledge Gaps
- **1 isolated node(s):** `amazon-android-tool`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 781 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ToolError` connect `ToolError` to `adb`, `FlowRecoveryTests`, `marketplace_flow.py`, `Window`, `build_change_us_steps`, `re`, `AttemptDeadline`, `otp.py`, `AddressDetailTests`, `RunnerTests`, `desktop.py`, `StopResetTests`, `screen`, `ProfileRegistry`, `build_steps`, `.test_only_confirmed_target_names_are_selected_for_one_start_command`, `MarketplaceFlowTests`, `UiBackendTests`, `AttemptDeadline`, `test_web_reg_flow.py`, `build_random_steps`, `build_common_steps`, `_visible`, `._refresh_devices`, `ProxyConfig`, `BatchDraft`, `account_flow.py`, `ProxyConfig`, `_find_scrolling`, `vision.py`, `BulkInputTests`, `route_list_menu`, `CountryRecoveryTests`, `build_create_address_steps`, `MoreLoginRegistrationTests`, `time`, `RunJob`, `CloudBridgeTests`, `build_post_auth_steps`, `build_reload_payment_steps`, `q7_state_machine.py`, `_edit_field`, `.test_b10_stalled_whatsapp_pauses_only_affected_phone`, `parse_column`, `ProfilesNavigationTests`, `core.py`, `build_web_reg_steps`, `swarmote_desktop.py`, `test_resume_state.py`, `cloud_adb`, `PROJECT_HANDOFF.md`, `settings.py`, `._run`, `CloudPhone`, `MoreLoginRandomTests`, `two_fa_setup_flow.py`, `prepare.py`, `two_fa.py`, `desktop.py`, `RegistrationState`, `run_batch`, `build_q1_steps`, `_choose_tail_target`, `NamePasswordFallbackTests`, `ParallelOcrTests`, `TwoFASetupPending`, `b9a`, `PostMenuStep`?**
  _High betweenness centrality (0.318) - this node is a cross-community bridge._
- **Are the 85 inferred relationships involving `ToolError` (e.g. with `_morelogin_adb_online()` and `_read_nodes_once()`) actually correct?**
  _`ToolError` has 85 INFERRED edges - model-reasoned connections that need verification._
- **What connects `amazon-android-tool` to the rest of the system?**
  _1 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `adb` be split into smaller, more focused modules?**
  _Cohesion score 0.0746031746031746 - nodes in this community are weakly interconnected._
- **Why does `Window` connect `Window` to `Proxy dự phòng trong RAM Implementation Plan`, `AttemptDeadline`, `desktop.py`, `StopResetTests`, `ProfileRegistry`, `CreateState`, `build_random_steps`, `Bàn giao trạng thái dự án — 13/11/2026`, `._refresh_devices`, `ProxyConfig`, `BatchDraft`, `SmoothScrollableFrame`, `list_cloud_phones`, `ProxyConfig`, `BulkInputTests`, `._build_main`, `Q3Q4FlowTests`, `MoreLoginRegistrationTests`, `RunJob`, `build_post_auth_steps`, `IncrementalBatchTests`, `._select`, `001 — Tách dữ liệu từng mẻ và đối chiếu số hàng`, `ToolError`, `swarmote_desktop.py`, `test_resume_state.py`, `._run`, `main`, `MachineCell`, `.test_morelogin_without_account_waits_and_can_continue_after_pasting`, `Phone`, `CloudPhone`, `prepare.py`, `desktop.py`, `RegistrationState`, `.__init__`, `PreparationProgressTests`, `PostMenuStep`?**
  _High betweenness centrality (0.109) - this node is a cross-community bridge._
- **Are the 105 inferred relationships involving `CloudPhone` (e.g. with `build_common_steps()` and `_clear_name_input()`) actually correct?**
  _`CloudPhone` has 105 INFERRED edges - model-reasoned connections that need verification._
- **Should `FlowRecoveryTests` be split into smaller, more focused modules?**
  _Cohesion score 0.12298387096774194 - nodes in this community are weakly interconnected._