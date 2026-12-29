---
type: "Soulsteads Test Case"
title: "CHAT-SCOPE-03: Choose explicit mentions or all allowed group messages"
description: "Executable Soulsteads test case CHAT-SCOPE-03."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-SCOPE-03"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 238
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector"]
x-soulsteads-role: "Enrolled Workspace owner and an isolated provider fixture operator."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["group-events", "mention-metadata", "room-and-sender-controls"], "required_roles": ["owner", "operator"], "required_build_keys": ["messaging", "chat-connector"]}
x-soulsteads-variants: ["slack", "discord"]
---

# CHAT-SCOPE-03: Choose explicit mentions or all allowed group messages

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Decide when an agent should respond in a Slack or Discord group without changing its access boundaries.

**Products:** Agent Messaging, Chat Connector

**Role:** Enrolled Workspace owner and an isolated provider fixture operator.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** slack, discord

### Preconditions / fixtures

- Use synthetic bot and member identifiers, group A, group B, a thread, a direct conversation and both authorized and unauthorized senders. Prepare Slack message event subscriptions for the conversation types and Discord channel visibility plus Message Content intent for unaddressed guild messages. Exercise missing subscriptions or content separately.
- Start with a saved legacy trigger and the provider’s original direct-message and thread policy. Record the baseline.

### Steps

1. Open the existing connector card after upgrade and replay a legacy trigger and an unaddressed thread reply.
2. Set **Group chat replies → Require an @mention**, save, restart and send a group message with an explicit mention of the installed bot.
3. Send unaddressed text, a plain display name, an explicit mention of a different identity and a thread reply lacking a direct bot mention.
4. Choose **All allowed messages**, save, restart and send an unaddressed eligible message in A. Repeat in B and as the excluded user.
5. Compare direct conversation behavior in both modes. Check a Slack thread under A and a Discord thread whose parent alone is allowed.
6. Restore the original mode, restart and replay the initial control events.

### Expected results

1. **Existing behavior** is selected. The provider’s previous trigger and thread behavior match the baseline.
2. One authorized prompt reaches the selected session and the reply stays in the authorized conversation.
3. No event is admitted as a direct mention of this bot. There are zero new model requests or bot replies.
4. Only the authorized sender in A gets one response. Group response mode has not changed the room or sender list.
5. The separate Slack direct-message policy still applies. Restricted Discord scope excludes DMs and requires the thread ID itself. An eligible thread reply keeps its thread target.
6. Legacy eligibility returns and the original trigger survives the mode round trip.

### Negative / recovery cases

- Deliver the provider’s missing-event or missing-content scenario separately. Preserve safe admission, restore required test permissions, and repeat the unaddressed positive case.
- With Slack DMs enabled, omit `allowedDirectMessages` to verify legacy sender admission. Restrict it to one `D` ID and repeat from a second DM. Only the selected DM may prompt. A restricted empty list denies both. Restore unrestricted DM rooms only after reviewing the change.
- With Slack's explicit group mode selected, verify that changing a legacy reply flag cannot silently override the visible mode. Restore **Existing behavior** and verify the prior flag still works.

### Pass criteria

- The only change between modes is eligible group reply admission. The full matrix of direct, thread, sender and room controls matches policy.

### Fail criteria

- A false mention triggers inference, the unaddressed positive event is lost in all mode, policy widens or duplicate event types produce multiple replies.

### Blocked criteria

- The fixture cannot deliver actual structured mention metadata or unaddressed message content.

### Evidence

- Saved mode transitions, intentional fixture metadata, per-event prompt and output counts, masked channel and thread targets.

### Cleanup

- Restore the original fixture policy and stop the synthetic transport.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
