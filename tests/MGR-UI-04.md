---
type: "Soulsteads Test Case"
title: "MGR-UI-04: Agents logical grouping"
description: "Executable Soulsteads test case MGR-UI-04."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-04"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 128
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner of two synthetic agent profiles"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-04: Agents logical grouping

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** See agent dependencies

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner of two synthetic agent profiles

**Severity:** P1

### Preconditions / fixtures

- Two named test profiles on distinct machines with one shared enrolled test service.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Agents and locate each known profile; verify name, kind, machine and observed/control state.
2. Inspect first profile’s resource groups and the shared service; compare second profile’s resources.
3. Follow one missing-path finding to the exact machine/resource and documented repair guidance.
4. Open shared service action and cancel; verify impact context is sufficient and service unchanged.
5. Refresh and return after fixture repair, ensuring resource identity/finding still matches.


### Expected results

1. Known profiles show their fixture names, kinds, machines and observation/control labels.
2. Each profile’s resource groups and the shared service match the seeded associations.
3. The missing-path finding identifies the correct machine and resource with documented repair guidance.
4. The action identifies its shared-service impact; cancel leaves the service unchanged.
5. After repair, refresh retains the same resource identity and reports its current finding state.

### Negative / recovery cases

- Cancel a shared-service action and verify both profiles still report the unchanged service.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Logical agent vs service/native identity clear; correct grouping and shared impact visible.
- Finding can be traced to exact resource, owner and next action.
- Cancel and refresh preserve correct profile identities and no accidental control.

### Fail criteria

- Resources assigned to wrong agent/machine, finding disappears without repair, or user cannot tell shared service impact.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Agent detail for both profiles, shared resource ID, cancel and updated finding.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
