---
type: "Soulsteads Test Case"
title: "MGR-UI-24: Long content and many rows"
description: "Executable Soulsteads test case MGR-UI-24."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-24"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 148
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Inventory observer using seeded long-content fixtures"
x-soulsteads-severity: "P2"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-24: Long content and many rows

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Scan real fleet data

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Inventory observer using seeded long-content fixtures

**Severity:** P2

### Preconditions / fixtures

- At least 100 disposable enrolled resource records using documented fixture setup, long Unicode names, paths and URLs.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open main list at baseline and seeded scale; record count and visible first action.
2. Find long name/path record by exact search and machine filter, confirm stable identity and copyable ID.
3. Inspect table/detail at desktop width; ensure truncated text has readable detail without swallowing action.
4. Repeat compact/mobile menu/filter and scroll; verify intended scroll region and accessible action.
5. Open record, return, clear filters, refresh data; confirm known records remain and timestamps clear.


### Expected results

1. Baseline and seeded counts are recorded with the main action visible.
2. Exact search and machine filtering identify the intended long-name record and copyable ID.
3. Desktop detail exposes full truncated content without covering the action.
4. Compact navigation and the intended scroll region keep the same action reachable.
5. Returning, clearing and refreshing retains the known records and understandable freshness information.

### Negative / recovery cases

- Search for an absent long identifier and clear the filter; the known record and action return without clipping or data loss.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Records discoverable under realistic density; long content readable through accessible details and stable IDs.
- No document-level overflow hides key controls; filters and scroll behave predictably.
- Returning/refreshing preserves or explicitly resets scope without record loss.

### Fail criteria

- Long labels obscure controls, wrong result, impossible copy/inspect, misleading pagination/no-match or overflow.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Seed counts, long-name record ID, desktop/mobile list and detail, filter and clear capture.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
