---
type: "Soulsteads Test Case"
title: "MGR-UI-07: Containers view"
description: "Executable Soulsteads test case MGR-UI-07."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-07"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 131
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Read-only observer and authorized test-container operator"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-07: Containers view

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Observe/control enrolled containers

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Read-only observer and authorized test-container operator

**Severity:** P0

### Preconditions / fixtures

- Rootless supported test container runtime, one enrolled read-only fixture and one controlled disposable container where explicitly permitted.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open empty Containers view, identify how it is populated and whether observation/control are available.
2. Open read-only enrolled container and compare status with actual fixture engine; verify no mutation control offered.
3. For explicitly controlled test container, open supported lifecycle action; inspect exact name/machine/effect, cancel and verify no change.
4. If authorized, perform harmless lifecycle operation on test container and confirm actual engine state, not dashboard prediction.
5. Refresh after container is stopped or unavailable and recover; record status freshness and explanation.


### Expected results

1. The empty view explains enrollment and distinguishes observation from available control.
2. The read-only record matches the fixture engine and offers no unauthorized mutation control.
3. The lifecycle preview names the exact container, machine and effect; cancel leaves it unchanged.
4. The authorized fixture operation produces the corresponding actual engine state.
5. Stopping and restoring the fixture yields understandable status and freshness changes.

### Negative / recovery cases

- Cancel a controlled fixture action and confirm engine state is unchanged; the read-only resource offers no mutation control.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Observed vs controlled containers distinguished; exact resource confirmation and cancellation clear.
- Authorized fixture action reflected by actual runtime state and Manager observation.
- Missing runtime/registration labeled, not claimed empty fleet.

### Fail criteria

- Observe-only control exposed, wrong target ambiguous, cancel changes state, or healthy status contradicts actual engine.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Container list/detail, role distinction, cancel and authorized fixture outcome, engine-state receipt.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
