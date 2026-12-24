---
type: "Product Test Surface"
title: "Agent Messaging"
description: "Soulsteads test plan concept: Agent Messaging."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/messaging.md"
---

# Agent Messaging

Private Workspace/chat access to backend agents.



## PRODUCT-MESSAGING-MSG-01: First agent reply

**Related journey:** [MSG-01](../tests/MSG-01.md) (same user capability, independently scoped product check).

**User job:** Talk to the team agent.

### Steps

1. Start Messaging Private Workspace with Harness backend.
2. Sign in.
3. Send: "Reply briefly and cite README.md if you read it."
4. Watch progress and completion.
5. Reload.

### Pass criteria

- Reply arrives; transcript persists.
- Agent name, backend, model/alias, workspace, tool state visible.
- Waiting status clears on completion.

### Fail criteria

- Agent labeled only local with no identity.
- Tool activity unavailable without explanation.
- Reload loses conversation/session unexpectedly.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-MESSAGING-MSG-02: Stop, approval, and attention

**Related journey:** [MSG-02](../tests/MSG-02.md) (same user capability, independently scoped product check).

**User job:** Interrupt or approve agent action safely.

### Steps

1. Start long turn.
2. Stop/cancel.
3. Trigger approval-required action if supported.
4. Deny once; repeat and approve once.

### Pass criteria

- Stop state is explicit; partial output preserved/labeled.
- Approval shows exact action and result.
- Needs attention absence is explained if no approval surface exists.

### Fail criteria

- Cancel looks like completion.
- Approval target ambiguous.
- User cannot tell whether approvals are disabled or elsewhere.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-MESSAGING-MSG-03: Connector configuration

**Related journey:** [MSG-03](../tests/MSG-03.md) (same user capability, independently scoped product check).

**User job:** Connect Telegram/Slack/Discord/Matrix/Mattermost/WhatsApp/web.

### Steps

1. Open Configuration.
2. Inspect each connector state.
3. Start setup for one connector.
4. Change backend/model defaults and save.

### Pass criteria

- Needs setup/off/built-in states are clear.
- Configure buttons have contextual accessible names.
- Save result and active backend are visible.

### Fail criteria

- Duplicate Configure/Save labels with no context.
- Saved backend differs from chat header without explanation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
