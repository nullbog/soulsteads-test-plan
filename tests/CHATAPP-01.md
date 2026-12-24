---
type: "Soulsteads Test Case"
title: "CHATAPP-01: Telegram flagship setup"
description: "Executable Soulsteads test case CHATAPP-01."
tags: ["soulsteads", "test-case", "chat", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CHATAPP-01"
x-soulsteads-source: "journeys/18-chat-app-integration.md"
x-soulsteads-phase: "chat"
x-soulsteads-order: 88
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHATAPP-01: Telegram flagship setup

Source: [journeys/18-chat-app-integration.md](../journeys/18-chat-app-integration.md)

**User job:** Chat with coding agent from Telegram

### Steps

1. Create bot/allowlist user
2. Connect backend
3. Send prompt, attachment, stop, approval

### Pass criteria

- Setup guided without source build/user-ID hack
- Agent identity/evidence visible

### Fail criteria

- BotFather/ID/env archaeology blocks completion

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
