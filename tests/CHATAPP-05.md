---
type: "Soulsteads Test Case"
title: "CHATAPP-05: Chat failure recovery"
description: "Executable Soulsteads test case CHATAPP-05."
tags: ["soulsteads", "test-case", "chat", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CHATAPP-05"
x-soulsteads-source: "journeys/18-chat-app-integration.md"
x-soulsteads-phase: "chat"
x-soulsteads-order: 92
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CHATAPP-04"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHATAPP-05: Chat failure recovery

Source: [journeys/18-chat-app-integration.md](../journeys/18-chat-app-integration.md)

Depends on: [CHATAPP-04](CHATAPP-04.md)

**User job:** Recover from disconnect/tool failure

### Steps

1. Disconnect backend
2. Send message
3. Reconnect/retry/cancel

### Pass criteria

- Status/retry safe
- Transcript preserved

### Fail criteria

- Silent hang/duplicate action

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
