---
type: "Soulsteads Test Case"
title: "MGR-UI-06: Storage view"
description: "Executable Soulsteads test case MGR-UI-06."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-06"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 130
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner of synthetic storage resources"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-06: Storage view

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Inspect storage safely

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner of synthetic storage resources

**Severity:** P1

### Preconditions / fixtures

- Test machine with one owned existing path, one harmless missing path and empty storage configuration.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Storage with empty fixture and identify how to register a supported resource.
2. On populated fixture verify machine, path, existence/free-space observation and scope labels against known test values.
3. Search existing path and missing path; no-match clear action restores records.
4. Follow missing path finding to exact resource and safe fix guidance; do not create arbitrary host paths.
5. Correct the fixture through documented registration or local owner action and refresh, compare status and timestamp.


### Expected results

1. The empty Storage view identifies its supported registration path or documentation.
2. The populated observation identifies the fixture machine, path, free space/existence and scope accurately.
3. Search returns matching records and a no-match state; clearing restores the list.
4. The missing-path finding opens its exact resource and safe repair guidance.
5. The documented correction changes the observed status and freshness timestamp on refresh.

### Negative / recovery cases

- Search a missing path and then clear the filter; the exact finding remains linked and unrelated records return.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Capacity/path observations clear, machine and status distinguished from control.
- Filters/empty state actionable; missing path has concrete next step.
- Fix updates the exact resource without affecting other records.

### Fail criteria

- Raw path with no next action, conflated missing/unobserved, empty data mistaken for zero capacity, or secrets in path evidence.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Empty view, known resource/path existence, filter and repaired status.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
