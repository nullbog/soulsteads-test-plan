---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-19: Mobile, foldable, keyboard and visual accessibility"
description: "Executable Soulsteads test case UI-ACCEPT-19."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-19"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 233
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Website and every actual web UI; Harness terminal separately"]
x-soulsteads-role: "Human tester on desktop and physical phone, plus browser operator for emulation."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-19: Mobile, foldable, keyboard and visual accessibility

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Operate the suite from my phone and with keyboard-only navigation without losing controls.

**Products:** Website and every actual web UI; Harness terminal separately

**Role:** Human tester on desktop and physical phone, plus browser operator for emulation.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P1

### Preconditions / fixtures

- Actual running app at recorded build, clean/seeded fixtures, browser version, desktop 1440x900 and 1280x800; emulated 320x640, 375x800, 411x814 folded, 749x654 unfolded; physical Android Fold if available.

### Steps

1. Open each home/login and first-use page; capture screenshot at each viewport with no clipped text, buttons or document-level horizontal overflow apart from intentionally scrollable panels.
2. Complete actual primary actions for each: Messaging send/stop/picker, Workboard issue review, Manager setup/status, Router alias/status, Skillstore search/review, Forge run detail, Gateway fixture decision, Computer viewer if supported.
3. Use keyboard-only Tab/Shift-Tab/Enter/Escape for a form and dialog; verify focus visible, named controls, order and return focus; check visible status changes with assistive technology where available.
4. On physical phone use on-screen keyboard, folded/unfolded or rotate, open the picker/dialog and complete/cancel; check composer and primary action remain reachable, no accidental send, state/draft preserved where documented.
5. Test supported light/dark or default theme, browser zoom 200%, reduced motion and contrast; verify long names, no-match filter, timestamps/timezone and meaningful status text.
6. Compare actual before/after captures and evidence; record separately visual issue, functional failure, and missing device/assistive technology.


### Expected results

1. Each actual viewport capture shows readable primary text and controls without unintended document-level overflow.
2. Each supported primary action completes on its actual product; unsupported lanes are explicitly recorded.
3. Keyboard order, named controls, visible focus and dialog return are verified, with assistive announcements where available.
4. The physical phone can complete or cancel the supported action with keyboard/rotation and documented draft preservation.
5. Supported themes, 200% zoom, motion and contrast settings keep long content, status and timestamps understandable.
6. Evidence distinguishes visual defects, functional failures and unavailable device or assistive-technology lanes.

### Negative / recovery cases

- Emulation demonstrates browser viewport only, not Android IME/fold/hinge behavior; no physical claim without device.
- Do not require a dark theme if not advertised; readability and accessible control in supported theme are required.

### Pass criteria

- All required primary actions reachable and complete without accidental mutation; no clipped fields, inaccessible labels or lost focus.
- Real device capture plus keyboard-only evidence distinguish from emulation; status not color-only and timestamps meaningful.
- Unsupported lanes clearly marked; actual running UI, not mock screenshot.

### Fail criteria

- Off-screen primary button, keyboard covers composer, dialog trap, overflow hides evidence, unreadable status, folding loses work, or simulation represented as real device.

### Blocked criteria

- No live app/physical device/assistive technology; corresponding lane blocked, other lanes may pass.

### Evidence

- Before/after actual PNGs per primary view, viewport/device/browser/DPR, keyboard and dialog observations, actual mobile capture, console errors and artifact links.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Clear only test browser profiles and close temporary views; retain redacted captures.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
