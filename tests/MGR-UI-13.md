---
type: "Soulsteads Test Case"
title: "MGR-UI-13: OpenClaw view"
description: "Executable Soulsteads test case MGR-UI-13."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-13"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 137
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager", "OpenClaw"]
x-soulsteads-role: "Owner of a disposable OpenClaw profile"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-13: OpenClaw view

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Enroll OpenClaw safely

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager, OpenClaw

**Role:** Owner of a disposable OpenClaw profile

**Severity:** P1

### Preconditions / fixtures

- One supported non-production OpenClaw profile/service and one unregistered fixture; release/source capability recorded.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open empty OpenClaw view, identify docs/first enrollment action; no phantom discovery.
2. Enroll supported selected fixture profile and record id, host and service evidence.
3. Inspect profile details and service status, compare actual process/reporting, follow known warning repair link.
4. Stop/restart only disposable service using appropriate authorized path; verify status then actual agent readiness separately if supported.
5. Refresh, filter and reopen profile; verify status and record remain stable.


### Expected results

1. The empty view gives the supported enrollment or documentation path without phantom profiles.
2. The selected fixture has the recorded profile ID, host and service evidence.
3. Details match the actual service observation and any warning points to its documented repair.
4. The authorized fixture restart changes observed service state; readiness is checked separately where supported.
5. Refresh, filtering and reopening preserve the same profile and current status.

### Negative / recovery cases

- Stop the test service and refresh; its profile remains identifiable with an unavailable observation until restored.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Empty state and next action clear; profile/service ownership visible.
- Observed state matches fixture and readiness is not inferred solely from process.
- Repair, refresh and record identity preserved.

### Fail criteria

- No enrollment guidance, aliases mistaken for real profiles, false ready or hidden warning.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Empty/populated view, profile ID, actual service and repair result.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
