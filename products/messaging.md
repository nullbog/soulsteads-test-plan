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

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging, Harness

**Role:** Signed-in agent user in a private fixture workspace

**Severity:** P0

### Preconditions / fixtures

- Actual Messaging Private Workspace exact published or source/dev build, owner login, capable fixture Harness or supported backend, harmless project README and deterministic reply. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Start Messaging Private Workspace with Harness backend.
2. Sign in.
3. Send: "Reply briefly and cite README.md if you read it."
4. Watch progress and completion.
5. Reload.

### Expected results

1. Private Workspace reports the selected Harness backend and local fixture workspace before the first message.
2. The signed-in view identifies the agent and shows an available composer for the fixture conversation.
3. The message appears once in the selected thread, and any citation in the reply corresponds to a recorded read of README.md.
4. Progress indicates an active turn and updates to a completed reply with waiting cleared. Agent, backend, model or alias, workspace and observed tool state can be identified.
5. Reload shows the original prompt and reply together in the same conversation with their completed state.

### Negative / recovery cases

- Use a documented unavailable fixture backend/model or cancel ordinary new-chat prompt; preserve transcript/selected identity and correct config through supported UI.

### Pass criteria

- Reply arrives; transcript persists.
- Agent name, backend, model/alias, workspace, tool state visible.
- Waiting status clears on completion.

### Fail criteria

- Agent labeled only local with no identity.
- Tool activity unavailable without explanation.
- Reload loses conversation/session unexpectedly.

### Blocked criteria

- Compatible test backend/runtime/model not available; deterministic fixture useful but not proof of live provider.

### Evidence

- Actual blank/composer/progress/reply/reload screens, transcript and backend/session IDs, fixture marker and cleared waiting status.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out or close disposable workspace/backend after saving evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-MESSAGING-MSG-02: Stop, approval, and attention

**Related journey:** [MSG-02](../tests/MSG-02.md) (same user capability, independently scoped product check).

**User job:** Interrupt or approve agent action safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging, Harness

**Role:** Agent user acting as the fixture approval owner

**Severity:** P0

### Preconditions / fixtures

- Actual Messaging with bounded long-running local model fixture and supported cancel UI; optional separate benign approval on local mock fixture with explicit owner consent. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Start long turn.
2. Stop/cancel.
3. Trigger approval-required action if supported.
4. Deny once; repeat and approve once.

### Expected results

1. The long turn enters a visible running or waiting state and exposes the supported Stop control.
2. Stopping changes the turn to cancelled or stopped, labels partial output if present, and returns the composer to a usable state.
3. A supported approval-required action appears as pending with its exact effect. If unavailable, the documented limitation is visible and the lane is recorded as blocked.
4. The denied request has no fixture effect. A separate approved request produces the expected effect once and leaves a clear decision status.

### Negative / recovery cases

- Cancel one turn and verify partial output labeled stopped and next prompt usable; for supported benign test decision cancel/deny with no effect, approve separate authorized request only, no real external effects.

### Pass criteria

- Stop state is explicit; partial output preserved/labeled.
- Approval shows exact action and result.
- Needs attention absence is explained if no approval surface exists.

### Fail criteria

- Cancel looks like completion.
- Approval target ambiguous.
- User cannot tell whether approvals are disabled or elsewhere.

### Blocked criteria

- Long-turn fixture or supported approval surface unavailable; cancel and approval lanes separate, no assumed attention queue.

### Evidence

- Pre/post stop actual transcript, time/status and next reply; approved/denied mock decision context and local receipt only, no secrets.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Finish/cancel all disposable turns; close mock decision fixture and stop test backend.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-MESSAGING-MSG-03: Connector configuration

**Related journey:** [MSG-03](../tests/MSG-03.md) (same user capability, independently scoped product check).

**User job:** Connect Telegram/Slack/Discord/Matrix/Mattermost/WhatsApp/web.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging

**Role:** Configuration operator choosing an agent backend and connector

**Severity:** P1

### Preconditions / fixtures

- Actual Messaging current build and disposable config, one dedicated approved provider test account only if real connector lane authorized; inspect all advertised connector states including limited ones. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open Configuration.
2. Inspect each connector state.
3. Start setup for one connector.
4. Change backend/model defaults and save.

### Expected results

1. Configuration opens on the actual agent or workspace settings and identifies which connector section is being edited.
2. Connector rows distinguish built-in, disabled and setup-required states with understandable actions.
3. The selected connector opens its own setup flow and labels the fields and prerequisites for that connector.
4. Saving a valid change confirms the chosen active backend and model on the settings or associated chat surface.

### Negative / recovery cases

- Use harmless missing/invalid required field and verify actionable refusal/no false connected status; correct fixture privately, verify actual first local or approved official-client reply after save. Distinguish restart vs live apply.

### Pass criteria

- Needs setup/off/built-in states are clear.
- Configure buttons have contextual accessible names.
- Save result and active backend are visible.

### Fail criteria

- Duplicate Configure/Save labels with no context.
- Saved backend differs from chat header without explanation.

### Blocked criteria

- Dedicated provider approval/account, supported connector or test backend unavailable; configuration/simulator does not prove official delivery.

### Evidence

- Actual config state/screens with credential fields blank/redacted, chosen backend and save receipt, visible active chat identity and actual official-client round trip if authorized.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Disconnect/remove only test configuration with owner consent; never revoke real credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
