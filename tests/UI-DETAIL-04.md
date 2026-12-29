---
type: "Soulsteads Test Case"
title: "UI-DETAIL-04: Attention queue consistency"
description: "Executable Soulsteads test case UI-DETAIL-04."
tags: ["soulsteads", "test-case", "27-detailed-ui-state-matrix", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "UI-DETAIL-04"
x-soulsteads-source: "journeys/27-detailed-ui-state-matrix.md"
x-soulsteads-phase: "27-detailed-ui-state-matrix"
x-soulsteads-order: 175
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard", "Gateway", "Forge"]
x-soulsteads-role: "Operator and authorized native fixture owner"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-DETAIL-04: Attention queue consistency

Source: [journeys/27-detailed-ui-state-matrix.md](../journeys/27-detailed-ui-state-matrix.md)

**User job:** See what needs humans

**Role / build:** Fixture owner/authorized role using actual running product, not mock; compare exact release/source and recorded viewport. Human approval for any real external account or consequential test operation.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Manager, Workboard, Gateway, Forge

**Role:** Operator and authorized native fixture owner

**Severity:** P0

### Preconditions / fixtures

- Benign local pending review, failed run and stale machine fixture; no real external actions.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Create each test item through normal supported workflow and capture owning app state/ID.
2. Open Manager or product-specific attention UI and record what it truly aggregates vs links/manual handoffs.
3. Find exact target, owner, age, reason and next action; follow native link and verify same item.
4. Resolve the harmless fixture through approved local action; confirm actual source status then refreshed attention.
5. Leave another fixture unresolved and compare counts/stale state; repeat from mobile.


### Expected results

1. Each fixture item has a source app, ID and initial state.
2. The attention view distinguishes actual aggregation from native links or manual handoffs.
3. The target, owner, age, reason and next action agree with the linked native item.
4. The approved resolution changes the source first and is reflected after attention refresh.
5. The unresolved control remains visible with consistent count/staleness, including on mobile.

### Negative / recovery cases

- Resolve one harmless item while leaving another unresolved; source state and any supported attention count retain the remaining ID.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Each advertised queue item matches source record; scope and freshness clear.
- User can reach precise next action and known outcome from mobile; resolution status updates only after source truth.
- Unsupported aggregation or disconnected app labeled rather than invented unified queue.

### Fail criteria

- Hidden/stale item, wrong destination/identity, dismissal mistaken for resolution, or native failure presented as all clear.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Item IDs, owning screens, attention before/after and unresolved control item.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
