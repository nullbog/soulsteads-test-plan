---
type: "Soulsteads Test Case"
title: "MGR-UI-03: Overview empty and populated"
description: "Executable Soulsteads test case MGR-UI-03."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-03"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 127
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Signed-in owner of empty and seeded fixtures"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-03: Overview empty and populated

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Understand fleet state

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Signed-in owner of empty and seeded fixtures

**Severity:** P0

### Preconditions / fixtures

- Separate fresh local-only and seeded reporting/unavailable test fleet, no automatic enrollment.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Sign in to fresh Overview and identify local console and empty inventory explanation.
2. Find first-tool/setup action and follow it to expected wizard or documented guide; cancel with no inventory mutation.
3. On seeded fixture, compare reporting machine, unavailable machine and missing path metrics with actual enrolled records.
4. Apply filter yielding one row then no match; clear it and confirm prior records remain.
5. Refresh, fix fixture path via supported setup, observe changed metric and timestamp, reload.


### Expected results

1. Fresh Overview identifies the local console and explains the empty team inventory.
2. The first-tool action reaches the documented path; cancel leaves inventory unchanged.
3. Machine and missing-path metrics agree with the seeded records and their actual state.
4. A single-result filter and no-match state are distinguishable; clearing restores the records.
5. The repaired fixture changes the relevant metric and freshness timestamp after refresh and reload.

### Negative / recovery cases

- Apply a no-match filter and clear it; inventory reappears instead of being mistaken for an empty installation.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Fresh empty state explains that Manager is running but no agents are enrolled.
- Overview metrics are truthful and meaningful, findings name concrete next action.
- Filter and recovery preserve inventory and update status.

### Fail criteria

- False green, empty-state dead end, filters dominate, resource totals contradict source or filters look like missing data.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Empty and populated Overview, filter/no-match and resolved finding screens.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
