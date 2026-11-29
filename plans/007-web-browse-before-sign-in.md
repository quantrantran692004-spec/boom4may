# Web browsing before Sign in Implementation Plan

> **For agentic workers:** Execute in this session using the executing-plans and test-driven-development skills. The user requested analysis, planning and finished code, then a stop without a live run.

**Goal:** Insert b2a and b2b between web b2 and b3 to browse the current Amazon catalogue and a random product before registration.

**Architecture:** Keep Browser actions in `amazon_android/web_reg_flow.py` and per-phone markers in `RegistrationState`. Reconcile the actual Browser screen and saved browse phase when Continue rebuilds the eleven-step factory. Preserve pre-existing local b3 fixes and tests.

**Tech Stack:** Python 3.11+, existing ADB, local OCR and unittest; no new dependencies.

**Spec:** User instructions and two illustrative screenshots from 29/11/2026; recorded in the existing Reg bằng web section of `STEP_INVENTORY.md` when completed. Screenshots are examples only; each phone has its own live layout and products.

## Global Constraints

- Sequence: b1 → b2 → b2a → b2b → b3 → existing b4–b9.
- b2a waits for rendered Amazon content, then uses repeated slow downward drags, 1600–2100 ms each, rather than a fling.
- b2b chooses a visible product without matching its name or the examples; waits 2–3 seconds after tap and verifies product content, scrolls slowly, views for 4–5 seconds after the final scroll, then Back and finds Sign in.
- Retain tap, scroll, wait and Back markers per phone through Stop/Continue. Ambiguous delivery pauses instead of repeating a tap or Back blindly.
- No live phone actions, restart, reset, or steps after the existing b9.

## Review Focus

1. Stale Android trees and a URL without rendered Amazon content must not permit browsing or Google Sign in.
2. Dynamic layouts, prices, tile positions and screen sizes must not depend on sample product names or seasonal headings.
3. A product page can have the same Search Amazon/Sign in header as the home page; recognize its content before tapping Sign in.
4. Stop during load/view or after Back must retain elapsed waits and avoid replaying side effects.
5. Registration forms already opened manually must reconcile to the shifted correct step; a scrolled catalogue must resume browsing rather than re-entering the URL.

### Task 1: Browse state, actions and reconciliation

**Files:** `amazon_android/web_reg_flow.py`, `amazon_android/post_menu.py`, `tests/test_web_reg_flow.py`, `tests/test_desktop_resume.py`.

**Interfaces:** `build_web_reg_steps(...)` returns eleven `PostMenuStep`s; `resume_web_index(phone, stop, state)` returns their actual zero-based index. New browse flags belong to `RegistrationState`.

- [x] Add failing tests for sequence, dynamic product targets, slow drags, load/view timing, Return/Sign in and Stop/Continue.
- [x] Run `.venv/Scripts/python.exe -m unittest discover -s tests -p test_web_browse.py -q`; confirm the missing browse behavior fails.
- [x] Implement b2a/b2b, per-phone state, live product checks and shifted resume indices; update desktop count assertion.
- [x] Run the web and desktop tests, then `.venv/Scripts/python.exe -m unittest discover -s tests -q`.

### Task 2: Documentation and graph

**Files:** Existing web sections in `PROJECT_HANDOFF.md`, `STEP_INVENTORY.md`, `PROJECT_INDEX.md`, `FLOW_PROGRESS.md`, `IMAGE_EVIDENCE.md`; generated `graphify-out/`.

- [x] Record behavior and distinguish screenshot review/mock tests from unperformed live actions.
- [x] Run `python -m graphify update .` and `python -m graphify tree`; verify b2a/b2b symbols exist.
- [x] Review the final diff and report completion, tests and remaining live verification. Follow the project sync rule only for the intended edits; preserve pre-existing local changes.

## Execution record — 29/11/2026

- Kept the existing b3 screenshot-first fix and its regression tests; no phone/desktop actions or process restarts were performed.
- New browse tests were run RED before implementation and GREEN afterward. A second RED/GREEN pass covered large screens, an above-fold product header and a returned catalogue without price labels.
- Final independent read-only review identified foreign-origin Sign in, dragging after the page disappears, listing/detail confusion and stale native form reconciliation. Added synthetic reproductions, observed failures, then fixed all four. Detail navigation now also waits for the previous catalogue body to be replaced; a URL change alone does not start product scrolling.
- Targeted verification after the review fixes: 41 web tests PASS. Full verification after the review fixes: `.venv/Scripts/python.exe -m unittest discover -s tests -q` — 763/763 PASS in 88.933 seconds (includes desktop integration). `git diff --check` passed.
- The two user images are illustrative only. Candidate prices/deal badges and viewport proportions come from each phone's fresh screenshot; product names and campaign wording are not fixed.
