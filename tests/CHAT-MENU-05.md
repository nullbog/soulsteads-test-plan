---
type: "Soulsteads Test Case"
title: "CHAT-MENU-05: Use scoped native session actions safely"
description: "Executable Soulsteads test case CHAT-MENU-05."
tags: ["soulsteads", "test-case", "34-chat-session-commands", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-MENU-05"
x-soulsteads-source: "journeys/34-chat-session-commands.md"
x-soulsteads-phase: "34-chat-session-commands"
x-soulsteads-order: 281
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector", "ACP", "Harness"]
x-soulsteads-role: "Authorized chat fixture operator and independent session reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["provider-session-controls", "isolated-scoped-sessions", "held-turn-and-capabilities"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["messaging", "chat-connector", "harness"]}
x-soulsteads-variants: ["telegram", "slack", "discord", "matrix", "mattermost", "whatsapp"]
---

# CHAT-MENU-05: Use scoped native session actions safely

Source: [journeys/34-chat-session-commands.md](../journeys/34-chat-session-commands.md)

**User job:** Cancel an active turn or inspect and compact the intended attached session from the provider's documented controls.

**Products:** Agent Messaging, Chat Connector, ACP, Harness

**Role:** Authorized chat fixture operator and independent session reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Use the selected synthetic provider, two isolated conversations and threads, two independently identified authorized actors plus a denied actor. Attach an instrumented compatible Harness session with a controllably held turn and another session with reduced capabilities; record its live command advertisement and exact provider entry points.
- Provision Discord's optional command IDs and the verified app or other native prerequisites where needed. For Slack, use addressed thread `!session`, `!cancel`, `!usage`, or `!compact`, optional slash commands with an exact same-channel message link, or the **Session** message shortcut. For Mattermost, use `/messaging_model cancel`, `usage`, or `compact`, or the individually registered argument-free aliases. Apply the same thread and actor checks to each entry point. [Slack linked controls](../tests/CHAT-SLACK-01.md) · [Mattermost registrations](../tests/CHAT-MM-01.md)
- Use Discord's registered `/messaging_cancel`, `/messaging_usage`, or `/messaging_compact`, Matrix's `!session` reaction or `!pick`, WhatsApp's linked self-chat `!session`, or Telegram's `/cancel`, `/usage`, and `/compact` text controls. Record which optional entries were provisioned and reached the receiver.

### Steps

1. Open the documented help or session control before a session exists and then in the selected live conversation. Compare available actions and their descriptions with the exact backend advertisement and current active turn.
2. Start a held harmless turn in conversation A. Request cancellation from the initiating actor through the selected documented entry point, then observe the backend's terminal state and independent effect counter.
3. Open a fresh control in A and request usage. Compare the response and known or missing token counts with the attached session and independent backend counters.
4. Request compaction once when advertised and eligible. Inspect the result, independent summary or checkpoint count, retained recent context and the other session's state.
5. Replay a used or expired selection, submit it as the other or denied actor and in conversation or thread B, and switch the attached backend before using an older control. Test unsupported commands and a concurrent held turn separately.
6. Simulate a lost acknowledgement for a state-changing action, inspect the outcome before issuing any new control, and restart the isolated consumer. Review guidance and the actual session state.

### Expected results

1. Controls do not create sessions or inference. They appear only when their required active turn or advertised capability exists, and descriptions explain session scope and that compaction changes context.
2. One request targets only the initiating actor's eligible turn in A. The acknowledgement reports a requested or unconfirmed cancellation rather than proving previously executed effects were undone; the backend and effect counter establish the actual result.
3. Usage is reported only for A's attached session, distinguishes unknown usage from zero and causes no ordinary inference, tool call or compaction.
4. One deliberate eligible compaction affects only the same session and produces a truthful result. The other session and its history remain unchanged.
5. Replayed, expired, wrong actor, wrong room or thread and stale-session controls cannot cancel, read or compact another binding. Unsupported and busy states are explicit and do not silently become ordinary prompts or create a new session.
6. An ambiguous response is not automatically repeated; inspection identifies any completed effect or leaves it unconfirmed. Restart does not replay a control or alter another session.

### Negative / recovery cases

- Use provider-supported duplicate delivery and modified identifiers, a missing provisioned command, invalid selection and actor without access; verify exact acknowledgement and zero unauthorized backend actions.
- If real provider accounts are used, follow the separately authorized [provider round trip](../tests/CHAT-SCOPE-04.md); a fixture does not establish actual provider delivery.

### Pass criteria

- The provider's documented entry point, actor and session binding, live capability, one-use state changes and truthful cancellation outcomes match independent counters.

### Fail criteria

- A stale or cross-scope control works, unsupported compaction is offered as executable, usage triggers inference, cancellation is represented as undo, or an uncertain change is retried automatically.

### Blocked criteria

- The selected provider fixture, required provisioned native entry point, independently observable sessions, held turn or capability advertisement is missing.

### Evidence

- Provider, Connector, Messaging and backend builds; masked room, actor and session digests; advertised action list; per-operation counts and observed cancellation, usage and compaction outcomes. Omit credentials, handles and transcript contents.

### Cleanup

- Settle only fixture turns, stop the synthetic provider and remove disposable chat, session and command registrations.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## Pass criteria

- Each selected provider variant has separate evidence for same-session usage, compaction and scoped cancellation.

## Fail criteria

- A partial run or a different provider or build is recorded as completing the selected variant.
