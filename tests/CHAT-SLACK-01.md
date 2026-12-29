---
type: "Soulsteads Test Case"
title: "CHAT-SLACK-01: Open the exact Slack thread from a linked slash command or shortcut"
description: "Executable Soulsteads test case CHAT-SLACK-01."
tags: ["soulsteads", "test-case", "37-scoped-chat-and-harness-work", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-SLACK-01"
x-soulsteads-source: "journeys/37-scoped-chat-and-harness-work.md"
x-soulsteads-phase: "37-scoped-chat-and-harness-work"
x-soulsteads-order: 291
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector", "Harness"]
x-soulsteads-role: "Socket Mode fixture operator and independent session reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["verified-socket-mode-app", "scoped-threads-and-requesters", "held-session-controls", "canonical-permalink-fixture", "independent-no-egress-counter"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["messaging", "chat-connector", "harness"]}
x-soulsteads-variants: ["linked-slash", "message-shortcut"]
---

# CHAT-SLACK-01: Open the exact Slack thread from a linked slash command or shortcut

Source: [journeys/37-scoped-chat-and-harness-work.md](../journeys/37-scoped-chat-and-harness-work.md)

**User job:** Use a private native menu to inspect or control the intended Slack thread.

**Products:** Agent Messaging, Chat Connector, Harness

**Role:** Socket Mode fixture operator and independent session reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** linked-slash, message-shortcut

### Preconditions / fixtures

- Use an isolated verified Socket Mode app fixture with the `commands` scope, Interactivity, an explicitly allowlisted `C` channel, and thread isolation on. Enable Slack private thread menus. Use two threads in the same channel with distinct active session IDs, a sibling channel, an allowed requester, a second member and a denied member.
- Provide an instrumented adapter with setting readback, supported and unsupported actions, one held turn and separate request and effect counts. Record Socket Mode acknowledgements and each outbound method in order. Let the configured Slack Web API fixture delay or change its `chat.getPermalink` response. Count any access to a pasted link or supplied response URL separately.

### Steps

1. Generate the Slack definitions with `python3 scripts/native_chat_commands.py slack` in Messaging. Verify the selected entries exist in the synthetic app registration and connect to the verified Socket Mode fixture.
2. For the linked-slash variant, issue `/messaging_status`, `/messaging_models` and `/messaging_model` with a same-channel permalink to a reply in thread A. For the shortcut variant, choose **Status**, **Model**, **Reasoning**, **Mode** and **Session** on an actual reply in thread A. Put a different thread or identifier in that reply’s body.
3. From the selected private menu open one advertised setting, apply a choice, and reopen the matching readout in A and B. Replay the action and try the same menu as the other member.
4. In the linked-slash variant try `/messaging_usage`, `/messaging_compact` and `/messaging_cancel` against A with its exact link. In the shortcut variant use **Session** for the advertised controls. Hold the requester’s turn, attempt cancellation as the other member, and then request cancellation as the owning member.
5. Repeat with missing and malformed links, a different workspace or channel link, conflicting shortcut coordinates, an empty thread, a missing capability, and a replayed Socket Mode envelope. Try `/messaging_help` without a link, then send one ordinary addressed message.
6. For a linked command, hold the canonical lookup for a reply in A, then return the matching permalink. Repeat with B’s root in the same channel, a different reply, a failed lookup and a pasted link that claims B’s root for A’s reply. For a shortcut, disable the lookup endpoint and open the controls on A’s reply.

### Expected results

1. The definitions include optional private commands and five message shortcuts. Generation makes no network calls and includes no credential. Startup recognizes the exact synthetic installation before accepting private actions.
2. The permalink or selected message resolves to A’s thread root, including for a reply. The menu and results stay private. The message body cannot supply a target or become a prompt. Opening controls does not send inference or create a new session.
3. The accepted setting is applied once to A and confirmed by its backend. B keeps its own selection and session. A different requester or replay cannot reuse the action.
4. Usage reads A’s advertised data without model inference. Compaction runs only when offered and only after one deliberate action. Cancellation targets only the owner’s held turn. Any acknowledgement is a stop request until the fixture confirms settlement.
5. Invalid, unauthorized, empty and unsupported controls cause zero inappropriate backend operations and never fall back to a recent thread. The read-only help works without a thread, and the subsequent addressed message follows ordinary delivery.
6. Socket Mode acknowledges first. Linked commands use the verified installation’s `chat.getPermalink` with the channel and reply timestamp. No action runs while waiting. Only a matching workspace, channel, message and root can reach A. A failed or mismatched lookup sends a private error without a thread ID and changes neither session. The shortcut uses the verified message directly with zero permalink lookups.

### Negative / recovery cases

- For a legacy help-only registration, verify private help still works and unregistered controls do not masquerade as provider commands. Include an unverified app, a disabled native option, and an excluded DM or externally shared channel.
- Verify that neither the pasted URL nor the response URL receives a request. Denied actors and malformed commands must trigger zero canonical lookups. If a state change is unconfirmed, inspect A before trying a fresh control.

### Pass criteria

- The exact provider envelope and origin select A, each scoped action agrees with independent counts, and ordinary messages still work.

### Fail criteria

- Thread or member identity is inferred, a link is fetched, a control leaks a private result, or a replay changes settings or triggers a second action.

### Blocked criteria

- The selected entry point, verified app, two active thread scopes, held turn or independently observed adapter is unavailable.

### Evidence

- Exact Agent Messaging, Chat Connector and Harness revisions, selected variant, synthetic envelope and action names, masked actor/thread/session IDs, acknowledgement order, API method counts, private error destination, target resolution and readback counts. Provider replay evidence applies to the synthetic transport.

### Cleanup

- Release or cancel the synthetic held turn and remove the disposable app, peer, session state and temporary definitions.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
