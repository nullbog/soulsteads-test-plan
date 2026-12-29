---
type: "Soulsteads Test Case"
title: "MGR-UI-08: Services view"
description: "Executable Soulsteads test case MGR-UI-08."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-08"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 132
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner of a controllable disposable service"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-08: Services view

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Understand running vs enrolled services

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner of a controllable disposable service

**Severity:** P0

### Preconditions / fixtures

- One real enrolled Linux user service with control enabled, one observational resource, and foreground/non-enrolled app.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Services and compare supported resource type, service name/machine and observation state with actual service manager.
2. Locate foreground or non-enrolled app in applicable view; confirm zero service rows is not treated as no running processes.
3. Open controlled fixture restart dialog, inspect exact target and shared dependencies, cancel and confirm no change.
4. With permission restart only test service and verify actual service status then native app first operation.
5. Stop or disconnect fixture and refresh state; restore and confirm same enrollment.


### Expected results

1. Service rows identify the actual enrolled service, machine and observed state.
2. A foreground or non-enrolled process is not falsely represented as an enrolled service.
3. The restart dialog names the target and shared impact; cancel does not change it.
4. The authorized restart is confirmed by the service manager and a native app operation.
5. Disconnect or stop changes the observation; restoration returns the same enrollment.

### Negative / recovery cases

- Cancel a restart and verify the service was not restarted; only an independently approved fixture restart changes its state.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Enrolled/observed/reachable/controlled and foreground distinctions clear.
- Cancel is no-op, approved restart exact and native app responds after it.
- Failed/stale state visible without false green.

### Fail criteria

- Wrong service selected, unexplained zero count, restart advertised without permission, or process status mistaken for app health.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Service list/detail, exact target and cancel receipt, service status and native app response.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
