---
type: "Soulsteads Test Case"
title: "CHAT-SCOPE-04: Authorize an actual provider round trip separately"
description: "Executable Soulsteads test case CHAT-SCOPE-04."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-SCOPE-04"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 239
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector"]
x-soulsteads-role: "Provider account owner, approved test sender and independent reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["provider"], "required_receipts": ["dedicated-account", "approved-audience", "provider-membership", "exclusive-consumer", "live-delivery-window"], "required_roles": ["owner", "sender", "reviewer"], "required_build_keys": ["messaging", "chat-connector"]}
x-soulsteads-variants: ["telegram", "slack", "discord", "matrix", "mattermost", "whatsapp"]
---

# CHAT-SCOPE-04: Authorize an actual provider round trip separately

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Know whether the selected app delivers real bot replies for the intended identity and room.

**Products:** Agent Messaging, Chat Connector

**Role:** Provider account owner, approved test sender and independent reviewer.

**Human gate:** true (authorize the exact test account, recipients, permitted messages, room and time window)

**Automation class:** chat

**Severity:** P0

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Record explicit fixture-owner approval for this provider and test window. Use a dedicated bot or linked device, private test room, controlled test members and harmless unique content. Confirm there is no second consumer.
- Record required event subscriptions, scopes and intents, room membership or encryption support, device status and the allowed test actions. No real credential goes in the record.

### Steps

1. Confirm the active account in the provider console and verify its saved identity in Messaging.
2. Resolve the approved room link or ID from the provider, review the result, save the narrow user and room list and restart the consumer.
3. Send one approved prompt through the actual chat application. Observe the provider’s final post and the matching completed backend turn.
4. Send an approved follow-up that refers to the first answer. Exercise the provider’s approved command or supported attachment path.
5. Stop the consumer and compare the provider’s delivered message count with completed turns and the fixture budget.

### Expected results

1. The account, workspace or server, bot membership and required event permissions match the approved test identity.
2. A single consumer reports a connection for exactly the approved account. The saved and observed room identities match.
3. Exactly one visible reply appears in the intended room and thread from the expected identity. The transcript and delivery evidence agree.
4. The follow-up retains the permitted context. The command or attachment produces the documented result on the real client.
5. No duplicate replies or unplanned recipients are recorded. The consumer stops without a second running instance.

### Negative / recovery cases

- If the room cannot be identified, stay disabled and obtain the exact permitted room ID. If delivery is uncertain, inspect provider receipts before retrying. Never expand the approved audience.

### Pass criteria

- Actual client and provider receipts prove identity, one delivery per eligible event, correct scope and continuity within the approved window.

### Fail criteria

- The bot replies twice, reaches another conversation, loses supported context or claims authentication without a live observation.

### Blocked criteria

- No dedicated account, permission for this run, suitable provider capability or client access. Simulated delivery cannot complete this case.

### Evidence

- Scoped authorization reference, masked account and room identifiers, sanitized provider receipts, backend outcomes, delivery counts and client screenshots.

### Cleanup

- Stop the test consumer, remove the dedicated test grants and fixtures as authorized, and verify no copy is still connected.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
