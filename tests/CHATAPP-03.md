---
type: "Soulsteads Test Case"
title: "CHATAPP-03: Matrix/Mattermost self-hosted"
description: "Executable Soulsteads test case CHATAPP-03."
tags: ["soulsteads", "test-case", "chat", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CHATAPP-03"
x-soulsteads-source: "journeys/18-chat-app-integration.md"
x-soulsteads-phase: "chat"
x-soulsteads-order: 90
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CHATAPP-02"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHATAPP-03: Matrix/Mattermost self-hosted

Source: [journeys/18-chat-app-integration.md](../journeys/18-chat-app-integration.md)

Depends on: [CHATAPP-02](CHATAPP-02.md)

**User job:** Use self-hosted chat safely

### Steps

1. Configure homeserver/team
2. Map room
3. Test limits/E2EE labels

### Pass criteria

- Limits honest
- Room mapping clear

### Fail criteria

- Unsupported feature implied

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
