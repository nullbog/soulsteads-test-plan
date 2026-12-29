---
type: "Soulsteads Test Case"
title: "CHAT-SCOPE-02: Keep admission and delivery equivalent across the connector migration"
description: "Executable Soulsteads test case CHAT-SCOPE-02."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-SCOPE-02"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 237
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector"]
x-soulsteads-role: "Enrolled Workspace owner and an isolated provider fixture operator."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["baseline-capabilities", "replay-stream", "independent-backend-counts"], "required_roles": ["owner", "operator"], "required_build_keys": ["messaging", "chat-connector", "messaging-baseline"]}
x-soulsteads-variants: ["telegram", "slack", "discord", "matrix", "mattermost", "whatsapp"]
---

# CHAT-SCOPE-02: Keep admission and delivery equivalent across the connector migration

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Use a selected app without widening access, changing the reply destination or losing existing conversations.

**Products:** Agent Messaging, Chat Connector

**Role:** Enrolled Workspace owner and an isolated provider fixture operator.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Record baseline and candidate Messaging builds and the exact Connector revision. Use separate copies of private disposable state, the same fixture event stream and a deterministic ACP responder.
- Include a text turn, follow-up, native command, supported attachment or explicit unsupported path, delivery error and shutdown. Record which capabilities the baseline supports.

### Steps

1. Start only the baseline consumer and replay the allowed event in A. Record transport acknowledgments, prompt count, session ID digest and exact reply destination. Stop that consumer.
2. Start only the candidate on a staged copy. Replay a new allowed event and follow-up in A with distinct event IDs.
3. Deliver an event in B from the allowed identity, an event in A from the denied identity, a bot echo and a duplicate of the first event.
4. Replay the supported command and media cases, including a provider-specific attachment boundary. Compare the candidate with the baseline.
5. Interrupt a delivery and reconnect. Observe the provider acknowledgment, retry or uncertain-delivery state, then deliver a fresh allowed event.
6. Stop gracefully, restart using the same state and send a final allowed follow-up.

### Expected results

1. One authorized event completes once. The baseline captures the provider-specific conversation key and any supported thread or topic information.
2. The connector produces one prompt and one final response per new event. A follow-up uses the same conversation binding and correct original thread or topic.
3. No excluded event creates a prompt, reply, new conversation or cross-room attachment fetch. Required transport acknowledgments still occur.
4. Commands stay local where documented. Media handling, captions, size refusals, formatting and visible progress retain the supported behavior for this provider.
5. No second generation is silently created for the uncertain delivery. The next event settles once in A, with provider-specific retry or recovery visible.
6. No consumer from the first run remains. Saved scope, device or session identity and supported conversation continuity survive.

### Negative / recovery cases

- Run `cargo test --locked --test wire_api_replay` for its covered transports and the applicable Matrix or WhatsApp integration suites separately. Record unsupported fixture capabilities explicitly.
- For a legacy standalone WhatsApp store, verify private migration on a dedicated owned copy. A mixed directory, linked file or group-writable folder must be refused without altering unrelated files.
- Hold a linked WhatsApp text callback while delivering an approval reaction. Confirm both callbacks enter before requesting shutdown. Hold both until cancelled and record when each is dropped. Both must settle before the device reports `Stopped`. A late callback from the old device must cause no prompt, approval or send, including after restart.

### Pass criteria

- All supported baseline capabilities continue, valid events route once and all four excluded events are contained.

### Fail criteria

- The candidate drops a supported event, changes a reply target, duplicates delivery, routes across rooms, changes an unrelated file or replaces linked state.

### Blocked criteria

- Baseline records, device protocol fixtures or isolated state copies are missing for this provider.

### Evidence

- Builds, capability comparison, sanitized event and ACP counts, session and destination digests, terminal receipts and restart result.

### Cleanup

- Stop both consumers and the fixture server. Remove only disposable session and device copies after preserving sanitized receipts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
