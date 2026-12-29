---
type: "Soulsteads Test Case"
title: "MGR-UI-11: MCP Registry"
description: "Executable Soulsteads test case MGR-UI-11."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-11"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 135
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager", "MCP fixture server"]
x-soulsteads-role: "Registry owner and fixture server operator"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-11: MCP Registry

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Enroll MCP servers

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager, MCP fixture server

**Role:** Registry owner and fixture server operator

**Severity:** P1

### Preconditions / fixtures

- Local registered fixture MCP server using supported documented transport; separate port-only resource; no external tool effect.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open empty MCP Registry; identify enrollment action or explicit documentation.
2. Register approved local test server with correct resource type, inspect validation and exact scoped identity.
3. Open registry detail and compare observed port and documented protocol verification, record tools only if app explicitly verifies them.
4. Stop fixture server and refresh; distinguish unavailable from missing/unknown verification.
5. Restore server and confirm observed status with a harmless supported capability check, not just port reachability.


### Expected results

1. The empty registry identifies supported enrollment or directs the user to documentation.
2. The approved server is registered under the intended local identity and resource type.
3. Detail matches the observed port; tools are claimed only when protocol verification actually reports them.
4. Stopping the fixture is shown as unavailable rather than a verified capability result.
5. Restoration is followed by both an updated observation and a real supported capability check.

### Negative / recovery cases

- Stop the test server; refresh reports unavailable or unverified rather than asserting its tools are ready.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Empty state points to a supported enrollment route; server identity and transport clear.
- Port reachability is not claimed protocol/tool readiness without actual proof.
- Failure and recovery status match known fixture.

### Fail criteria

- Registry dead end, port status mislabeled MCP ready, wrong host/transport, or stale proof displayed as fresh.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Empty view, registration preview, protocol/port distinction, stopped/recovered resource state.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
