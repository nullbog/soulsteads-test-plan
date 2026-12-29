---
type: "Soulsteads Test Case"
title: "UI-DETAIL-01: Empty loading error success states"
description: "Executable Soulsteads test case UI-DETAIL-01."
tags: ["soulsteads", "test-case", "27-detailed-ui-state-matrix", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "UI-DETAIL-01"
x-soulsteads-source: "journeys/27-detailed-ui-state-matrix.md"
x-soulsteads-phase: "27-detailed-ui-state-matrix"
x-soulsteads-order: 172
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard", "Skillstore and applicable native UIs"]
x-soulsteads-role: "Signed-in owner of a disposable record"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-DETAIL-01: Empty loading error success states

Source: [journeys/27-detailed-ui-state-matrix.md](../journeys/27-detailed-ui-state-matrix.md)

**User job:** Understand every screen

**Role / build:** Fixture owner/authorized role using actual running product, not mock; compare exact release/source and recorded viewport. Human approval for any real external account or consequential test operation.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Manager, Workboard, Skillstore and applicable native UIs

**Role:** Signed-in owner of a disposable record

**Severity:** P0

### Preconditions / fixtures

- Seven actual dashboards, both empty and seeded fixture records, supported test service pause/restore.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open actual product with empty state; record first action and explanation per screen.
2. Create one harmless fixture record via supported UI/owner route and confirm populated state.
3. Use filter with no match and clear it; confirm known record still exists.
4. Observe legitimate loading from a slow test fixture and stop/disconnect test service; capture unavailable/stale/error and last observed time.
5. Restore service or retry and confirm exact prior record, correct status and first action.


### Expected results

1. The empty screen explains its state and identifies its first action.
2. The supported fixture creation produces a visible populated record.
3. The no-match state is identified as filtered and clearing it restores the record.
4. Loading is distinct from empty; disconnection shows an error or stale state with last observation.
5. Recovery shows the same prior record, current status and appropriate action.

### Negative / recovery cases

- Disconnect the fixture after a populated observation; stale/error is distinct from an empty list and recovery restores the same record.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Empty, filter-empty, loading, stale/error and populated distinct and actionable.
- No placeholder is presented as actual data; last observation timestamp and retry visible.
- Restored state matches fixture and no secret captured.

### Fail criteria

- Blank/dead-end screen, stale green, zero count during load, record lost, or no recovery path.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Per app state matrix with live screenshots and fixture state, timestamps, recovery.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
