---
type: "Soulsteads Test Case"
title: "MGR-UI-14: Activity scope"
description: "Executable Soulsteads test case MGR-UI-14."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-14"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 138
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Fixture operator reviewing audit activity"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-14: Activity scope

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Audit Manager actions

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Fixture operator reviewing audit activity

**Severity:** P1

### Preconditions / fixtures

- Seed Manager fixture operations: one success, cancel, failure and unresolved external/native item.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Activity and identify Manager-only versus other linked product evidence scope.
2. Perform a benign documented fixture operation; record exact object/actor and success receipt.
3. Cancel a preview and observe no mutation; record whether cancel is auditable per build.
4. Filter outcome/time/machine, open exact failure detail and correlate to known fixture reason.
5. Refresh/export if supported, inspect redacted outcome and reopen link; verify no raw secret and scope label.


### Expected results

1. Activity labels Manager-owned evidence separately from linked product activity.
2. The benign operation has an identifiable actor, object and actual receipt.
3. Cancel produces no mutation; the build’s actual audit treatment of cancellation is recorded.
4. Filters locate the specific fixture failure and its matching reason.
5. Refresh or supported export preserves the scope and redacts secrets while the link remains usable.

### Negative / recovery cases

- Cancel a preview and inspect the documented audit treatment; no mutation receipt or secret appears.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Actor, target, outcome, time and scope understandable for each supported record.
- Filter and drilldown match actual fixture operations; cancellation not represented success.
- Export if provided preserves meaning and redaction.

### Fail criteria

- Jargon/ambiguous scope, success without operation receipt, hidden failure, secret in view/export.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Activity records and exact fixture receipts, filter/empty state, sanitized export if supported.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
