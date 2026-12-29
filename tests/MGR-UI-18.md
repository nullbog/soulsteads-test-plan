---
type: "Soulsteads Test Case"
title: "MGR-UI-18: Filters search saved scopes"
description: "Executable Soulsteads test case MGR-UI-18."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-18"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 142
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Signed-in inventory observer"
x-soulsteads-severity: "P2"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-18: Filters search saved scopes

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Find resources at scale

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Signed-in inventory observer

**Severity:** P2

### Preconditions / fixtures

- Seed 12 fixture resources on two named machines; one distinctive match, one no-match query.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open unfiltered view, record total and known resource ID.
2. Search distinctive term, verify expected count/resource, then apply specific machine/status filter.
3. Search no-match, confirm empty copy distinguishes filters from no inventory and offers clear/reset.
4. Clear filters, confirm initial resource and count restored; if supported save/restore scope.
5. Reload/back or open detail and return, check retained scope as documented; repeat mobile filters.


### Expected results

1. The unfiltered count includes the known fixture resource.
2. Search and machine/status filters return the expected record and count.
3. No-match copy attributes the result to filters and offers a clear or reset action.
4. Clearing restores the original records and count; supported saved scope restores the same selection.
5. Reload, back and detail return follow the documented scope behavior, including on mobile.

### Negative / recovery cases

- Use a no-match query and clear it; the empty state explains the filter and restores the prior known record.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Visible active criteria, result counts and clear/reset; known record never disappears from underlying inventory.
- Scope persistence explained and correct, back/detail navigation not misleading.
- Mobile filter controls reachable.

### Fail criteria

- No-match looks data loss, filters invisible, wrong machine filter, unexpected reset or blocked clear action.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Unfiltered/match/no-match/cleared views, resource ID, mobile filters.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
