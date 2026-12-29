---
type: "Soulsteads Test Case"
title: "MGR-UI-17: Health consistency"
description: "Executable Soulsteads test case MGR-UI-17."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-17"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 141
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager and enrolled fixture service"]
x-soulsteads-role: "Operator of a synthetic health failure"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-17: Health consistency

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Trust status across pages

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager and enrolled fixture service

**Role:** Operator of a synthetic health failure

**Severity:** P0

### Preconditions / fixtures

- One enrolled fixture with actual working state, then known missing path or stopped service; multiple relevant Manager views.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Overview, Agents, Machines, Services and Applications for exact fixture identity; capture state and timestamps.
2. Introduce harmless fixture failure by stopping test service or using documented missing path state.
3. Refresh relevant views, compare expected observed/unavailable/stale reason and ensure path finding stays linked to exact record.
4. Repair via documented authorized fixture step, independently check native response.
5. Refresh all views after repair; verify each status describes its scope/freshness and no unresolved finding lost.


### Expected results

1. Each view identifies the same fixture and its observation scope and timestamp.
2. The harmless stop or missing-path condition is present in the fixture source.
3. Refreshed views show the appropriate observed, stale or unavailable reason against the correct record.
4. The documented repair succeeds and the native response independently confirms recovery.
5. All refreshed views describe their own current scope and retain any unresolved finding.

### Negative / recovery cases

- Stop the fixture service and compare all relevant views; none may continue to claim current healthy state without a stale label.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Consistent identity across pages, status scoped to observation/control/readiness and timestamp.
- Cause and next action describe actual failure; repair independently verified.
- No contradictory green without reason; historical finding remains traceable where supported.

### Fail criteria

- Overview red and Applications green with no explanation, generic error, unobserved labeled ready, or hidden unresolved finding.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Same resource before/broken/repaired across views, corroborating native response and times.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
