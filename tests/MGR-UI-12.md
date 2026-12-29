---
type: "Soulsteads Test Case"
title: "MGR-UI-12: Hermes view/discovery"
description: "Executable Soulsteads test case MGR-UI-12."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-12"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 136
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager", "Hermes"]
x-soulsteads-role: "Owner of a disposable Hermes profile"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-12: Hermes view/discovery

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Enroll Hermes profiles

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager, Hermes

**Role:** Owner of a disposable Hermes profile

**Severity:** P1

### Preconditions / fixtures

- Supported enrolled Hermes fixture profile and shared gateway; actual version and available plugin operations documented.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Hermes view empty, identify manual enrollment/discovery instructions before any action.
2. Enroll an explicitly selected fixture profile via supported path, compare reported identity and service dependencies.
3. Inspect plugins list and available lifecycle controls; distinguish installed, enabled configuration and actually loaded runtime state.
4. For fixture-only supported plugin control, preview exact plugin/impact; cancel; if permission granted, apply and verify separate runtime restart if documentation requires.
5. Refresh profile and shared gateway status; compare source state and no unintended changes to unrelated agents.


### Expected results

1. The empty Hermes view explains the supported enrollment or discovery path.
2. The selected fixture profile and service dependencies match their actual identity.
3. The view distinguishes installed plugins, enabled configuration and runtime-loaded state where reported.
4. The preview names the plugin and impact; cancel is a no-op and an approved change includes any required restart.
5. Refresh reflects the source state and unrelated agent records remain unchanged.

### Negative / recovery cases

- Cancel the fixture plugin preview; enabled configuration and unrelated profiles remain unchanged.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Profile and shared dependencies clear; discovery/enrollment explicitly approved.
- Plugin configuration vs active runtime truth distinct; unsupported removal/disable not implied.
- Cancel no-op and approved change scoped to fixture, user knows restart requirement.

### Fail criteria

- Jargon empty state, invisible shared impact, unverified plugin status or change without explicit target.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Hermes profile and resource screenshots, plugin status and actual supported control outcome.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
