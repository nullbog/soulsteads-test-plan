---
type: "Soulsteads Test Case"
title: "MGR-UI-21: Mobile Manager"
description: "Executable Soulsteads test case MGR-UI-21."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-21"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 145
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Authorized fixture owner on compact viewport and phone"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-21: Mobile Manager

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Decide/repair from phone

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Authorized fixture owner on compact viewport and phone

**Severity:** P1

### Preconditions / fixtures

- Actual running console, desktop and emulated 390x844, 411x814, 749x654; physical phone separately over authorized remote route.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Sign in on desktop and compact viewport, confirm visible Overview and menu without clipped primary controls.
2. Open Agents, Applications, Setup and Vault; inspect filters/tabs/dialogs and reach primary action for each.
3. Complete harmless supported fixture setup/review task, then cancel another dialog; check keyboard open and touch target usability.
4. Rotate/resize or unfold, verify current page and draft remain according to documented contract.
5. On actual phone over authorized private path repeat primary navigation and one action; label physical vs emulated result.


### Expected results

1. Desktop and compact sign-in reach an unclipped Overview and usable menu.
2. Each named view exposes its supported filters, tabs, dialogs and primary action.
3. The harmless fixture task completes and a separate cancel is a no-op with usable touch controls.
4. Resize or rotation preserves the current page and draft as documented.
5. The authorized phone reaches the same supported navigation and action; device evidence is labeled separately.

### Negative / recovery cases

- Cancel a compact-screen dialog; no fixture mutation occurs and the current page remains navigable with the keyboard open.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- No document-level overflow hides controls, touch menu/actions reachable.
- Focus and draft behavior clear after resize/keyboard, supported primary operation succeeds.
- Physical device proof separate from simulated viewport.

### Fail criteria

- Menu shifts action off-screen, keyboard hides submit, unintended action, lost input, or emulated screenshot claimed physical.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Desktop/three emulated viewports, actual phone screenshot if available, device/keyboard state and action result.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
