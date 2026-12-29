---
type: "Soulsteads Test Case"
title: "MGR-SETUP-05: Connect chat wedge"
description: "Executable Soulsteads test case MGR-SETUP-05."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-05"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 117
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-04"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager", "Messaging"]
x-soulsteads-role: "Workspace owner and synthetic chat sender"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-05: Connect chat wedge

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-04](MGR-SETUP-04.md)

**User job:** Set up Messaging/backend/chat app

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Agent Manager, Messaging

**Role:** Workspace owner and synthetic chat sender

**Severity:** P1

### Preconditions / fixtures

- Actual Manager selected build and Messaging Private Workspace with compatible test Harness/backend; official chat lane only dedicated preauthorized test bot/account, deterministic loopback path separately.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Install/configure Messaging
2. Connect backend
3. Optional Telegram/Slack/Discord
4. Send first message


### Expected results

1. Messaging is installed and configured using the supported path.
2. The selected backend is connected or its blocker is visible.
3. Any supported optional connector has its own documented setup and identity.
4. A real harmless message receives the expected first reply with the correct identity and boundary.

### Negative / recovery cases

- Use local fixture missing backend or invalid published field, observe explicit setup status, correct supported config and obtain actual first reply; optional connector unsupported per lane.

### Pass criteria

- First reply verified
- Identity/boundary visible

### Fail criteria

- Connector archaeology blocks

### Blocked criteria

- Actual service, compatible test backend/model or dedicated approved official chat client unavailable; package receipt not first reply.

### Evidence

- Manager checklist/receipt and actual Messaging backend/model identity, local first transcript ID; if authorized, official-client exact reply and status; error/recovery.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Disconnect only test connector after approved cleanup, stop fixture processes and redact credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
