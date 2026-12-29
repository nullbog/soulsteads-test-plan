---
type: "Soulsteads Test Case"
title: "MGR-UI-19: Dialogs confirmations"
description: "Executable Soulsteads test case MGR-UI-19."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-19"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 143
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Authorized fixture operator using keyboard"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-19: Dialogs confirmations

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Avoid destructive mistakes

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Authorized fixture operator using keyboard

**Severity:** P0

### Preconditions / fixtures

- One disposable controlled service and documented supported configuration operation; other resources read-only.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open a supported fixture action, inspect dialog name, exact target, impact and cancel control.
2. Cancel using visible control, confirm no receipt of mutation and focused control returns.
3. Use keyboard Escape if supported, repeat confirmation and verify dialog can be reviewed at compact viewport.
4. With explicit fixture consent apply only the benign selected action; compare actual state and Manager receipt.
5. On a read-only resource check visible disabled/unavailable explanation; refresh and ensure no misleading pending state.


### Expected results

1. The dialog names the selected target, impact and cancellation control.
2. Cancel creates no mutation receipt and returns focus to the invoking control.
3. Supported Escape and compact-layout review preserve the ability to inspect or cancel the action.
4. The approved benign action yields matching real state and Manager receipt.
5. Read-only resources explain unavailable controls and refresh shows no false pending action.

### Negative / recovery cases

- Cancel the named action by its visible control or supported Escape; source state stays unchanged and focus returns appropriately.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Exact effect/target/approval visible and accessible; cancel no-op.
- Approved test operation outcome independently confirmed and audit understandable.
- Focus restored and unsupported actions clear.

### Fail criteria

- Vague native dialog, accidental mutation on cancel, duplicate action, wrong target, or unavailable control with no explanation.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Dialog and focus before/cancel/approved, actual fixture state and Activity receipt.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
