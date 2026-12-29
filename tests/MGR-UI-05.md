---
type: "Soulsteads Test Case"
title: "MGR-UI-05: Machines reporting"
description: "Executable Soulsteads test case MGR-UI-05."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-05"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 129
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner of local and remote fixture machines"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-05: Machines reporting

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Know machine reachability

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner of local and remote fixture machines

**Severity:** P0

### Preconditions / fixtures

- Local and authorized remote test machine enrolled using supported host identity; one disconnected fixture.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Machines; compare local/remote names, reported address, last observed time and status.
2. Select Add machine; enter harmless test host via supported UI and inspect required owner/identity fields and validation.
3. With fixture authorization enroll and refresh; verify stable machine record, independent of hostname display.
4. Disconnect test machine normally, wait documented refresh interval, verify stale vs unavailable state and reason.
5. Reconnect and refresh; confirm same record returns reporting, no duplicate or false ready.


### Expected results

1. Machine names, addresses, observation times and statuses match the local and remote fixtures.
2. The supported form identifies required owner and host identity fields and validates input.
3. The approved enrollment creates one stable machine record with its displayed identity.
4. Disconnect produces the documented stale or unavailable state and reason after the observation interval.
5. Reconnect returns that same record to reporting without a duplicate or unsupported readiness claim.

### Negative / recovery cases

- Disconnect the second fixture and refresh; the machine is stale or unavailable rather than falsely healthy, then reconnects under the same ID.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Machine identity/last-known state and next repair step clear.
- Successful supported enrollment visible and remote status agrees with actual fixture.
- Disconnect/reconnect preserves stable record; absent observation not labeled healthy.

### Fail criteria

- Unexplained offline state, wrong target, duplicate machine, unsupported enrollment guessed, or stale reported as fresh.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Machine rows before/after enroll, disconnected reason, timestamps and recovery.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
