---
type: "Test Journey"
title: "Chat app integration"
description: "Soulsteads test plan concept: Chat app integration."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/18-chat-app-integration.md"
---

# Chat app integration

## CHATAPP-01: Telegram flagship setup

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

## CHATAPP-02: Slack/Discord team channel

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

## CHATAPP-03: Matrix/Mattermost self-hosted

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

## CHATAPP-04: Chat approval and escalation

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

## CHATAPP-05: Chat failure recovery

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
