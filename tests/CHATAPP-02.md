---
type: "Soulsteads Test Case"
title: "CHATAPP-02: Slack/Discord team channel"
description: "Executable Soulsteads test case CHATAPP-02."
tags: ["soulsteads", "test-case", "chat", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CHATAPP-02"
x-soulsteads-source: "journeys/18-chat-app-integration.md"
x-soulsteads-phase: "chat"
x-soulsteads-order: 89
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CHATAPP-01"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHATAPP-02: Slack/Discord team channel

Source: [journeys/18-chat-app-integration.md](../journeys/18-chat-app-integration.md)

Depends on: [CHATAPP-01](CHATAPP-01.md)

**User job:** Use agent in team channel

### Steps

1. Install app/bot
2. Map channel/thread to project/agent
3. Mention, approve, deny

### Pass criteria

- Thread/project boundary clear
- Approval exact

### Fail criteria

- Cross-channel leakage or trigger confusion

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
