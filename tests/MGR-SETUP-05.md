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
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-SETUP-04"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-05: Connect chat wedge

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-04](MGR-SETUP-04.md)

**User job:** Set up Messaging/backend/chat app

### Steps

1. Install/configure Messaging
2. Connect backend
3. Optional Telegram/Slack/Discord
4. Send first message

### Pass criteria

- First reply verified
- Identity/boundary visible

### Fail criteria

- Connector archaeology blocks

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
