---
type: "Soulsteads Test Case"
title: "MGR-UI-22: Keyboard and screen reader"
description: "Executable Soulsteads test case MGR-UI-22."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-22"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 146
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Keyboard-only fixture user and screen-reader tester where available"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-22: Keyboard and screen reader

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Operate without mouse/vision

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Keyboard-only fixture user and screen-reader tester where available

**Severity:** P1

### Preconditions / fixtures

- Actual console and fixture form/dialog/status with keyboard and assistive technology where available.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Start sign-in via keyboard only; verify focus visibility and meaningful field names.
2. Tab through Overview navigation to selected resource detail; record order and contextual button labels.
3. Open fixture confirmation dialog, Tab across controls, Escape/cancel; verify focus returns to invoking control.
4. Trigger benign validation error/status update, inspect visible and screen-reader announcement once; correct and submit test form.
5. Refresh/re-render while control is focused, verify predictable focus and continued keyboard task completion.


### Expected results

1. Keyboard sign-in exposes visible focus and meaningful field names.
2. Tab order reaches navigation and the intended detail with contextual button names.
3. The dialog is operable by keyboard and cancel or Escape returns focus to its opener.
4. Validation and status are visible and announced where supported; the corrected fixture form submits.
5. Refresh or rerender leaves focus predictable enough to continue the keyboard task.

### Negative / recovery cases

- Trigger a required-field error and cancel a dialog; the message is discoverable and focus returns without applying a change.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Primary task keyboard-completable; names convey exact role/resource and no focus trap.
- Error/status changes readable and announced where tested, focus remains visible.
- Cancel restores meaningful focus; rerender stable.

### Fail criteria

- Unlabeled duplicate controls, unreachable action, focus loss/trap, status only color or repeated announcements.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Keyboard path, focus screenshots, accessibility observations, labeled dialog and status.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
