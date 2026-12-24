---
type: "Soulsteads Test Case"
title: "CHATAPP-04: Chat approval and escalation"
description: "Executable Soulsteads test case CHATAPP-04."
tags: ["soulsteads", "test-case", "chat", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CHATAPP-04"
x-soulsteads-source: "journeys/18-chat-app-integration.md"
x-soulsteads-phase: "chat"
x-soulsteads-order: 91
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CHATAPP-03"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHATAPP-04: Chat approval and escalation

Source: [journeys/18-chat-app-integration.md](../journeys/18-chat-app-integration.md)

Depends on: [CHATAPP-03](CHATAPP-03.md)

**User job:** Decide from chat without losing audit

### Steps

1. Trigger sensitive action
2. Approve/deny/expire from chat
3. Inspect Workboard/Gateway evidence

### Pass criteria

- Exact request/expiry/consequence
- Audit linked

### Fail criteria

- Chat approval vague or unaudited

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
