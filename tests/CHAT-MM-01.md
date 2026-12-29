---
type: "Soulsteads Test Case"
title: "CHAT-MM-01: Preserve legacy Mattermost controls alongside optional aliases"
description: "Executable Soulsteads test case CHAT-MM-01."
tags: ["soulsteads", "test-case", "37-scoped-chat-and-harness-work", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-MM-01"
x-soulsteads-source: "journeys/37-scoped-chat-and-harness-work.md"
x-soulsteads-phase: "37-scoped-chat-and-harness-work"
x-soulsteads-order: 292
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector", "Harness"]
x-soulsteads-role: "Private callback fixture operator and independent requester reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["legacy-registration-baseline", "selected-alias-registration-set", "private-proxy-and-team-scope", "independent-backend-counters"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["messaging", "chat-connector", "harness"]}
x-soulsteads-variants: ["legacy", "aliases"]
---

# CHAT-MM-01: Preserve legacy Mattermost controls alongside optional aliases

Source: [journeys/37-scoped-chat-and-harness-work.md](../journeys/37-scoped-chat-and-harness-work.md)

**User job:** Operate a bound Mattermost thread with the original registrations or add direct aliases without widening access.

**Products:** Agent Messaging, Chat Connector, Harness

**Role:** Private callback fixture operator and independent requester reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** legacy, aliases

### Preconditions / fixtures

- Run the private POST callbacks against a synthetic Mattermost server and scoped proxy. Seed separate opaque fixtures for bot token, proxy key, two original registration tokens, and a distinct token for each enabled alias. Use two teams or thread roots, an authorized requester and another allowed user.
- Prepare one active session with model, effort, mode, usage, compaction and cancellation controls as applicable, one empty thread, one held turn and a pending file review. Observe session and action counters without recording credential values.

### Steps

1. Generate the baseline Mattermost definitions, then generate optional definitions with `python3 scripts/native_chat_commands.py mattermost --aliases`. Configure just the original registrations for the legacy variant, or those registrations plus all selected aliases for the aliases variant.
2. From a permitted thread invoke `/messaging_help`, `/messaging_help live`, `/messaging_model`, and the documented `/messaging_model` arguments for status, models, effort, mode and approval. Compare with the direct aliases when enabled.
3. Exercise usage and compact with the legacy arguments or `/messaging_usage` and `/messaging_compact` in the alias lane. Open a held turn and request cancellation through the selected lane as the wrong actor and then as the active requester.
4. Try an unregistered alias, an optional alias with arguments or the wrong registration token, duplicate token configuration, a spoofed team or channel, a mismatched thread, a missing proxy key and a replayed callback. Check actions for wrong requester and nonce.
5. Restart the isolated service with aliases omitted and use the original two registrations again. In a disposable variant where a callback outcome is uncertain, read current settings and operation counts before retrying.

### Expected results

1. Baseline definitions retain `messaging_help` and `messaging_model`. The opt-in definitions are argument-free and keep independent token fields. Definition generation makes no requests. Legacy startup requires no alias tokens.
2. Responses are private and correspond to the original team, channel, thread and requester. Alias controls and the original command route execute equivalent supported actions, including the one-use review. Opening a menu does not start inference.
3. Each supported action reaches the exact attached session. Usage is read-only, compaction counts once, and a request to cancel another user’s turn does not take effect. The requester receives an acknowledgement tied to the held turn, not a claim about undoing earlier effects.
4. Invalid and stale requests do not forward an action or use a response URL. A bad or colliding registration is refused without weakening the other token, proxy, membership and scope checks. Previously opened actions are single-use.
5. The original registrations still work after removal and restart with earlier saved conversation state. The uncertain outcome is identified from readback or remains unconfirmed, without automatic replay.

### Negative / recovery cases

- Exercise teamless direct messages, unknown/forged thread roots, answer replay, and missing advertised capabilities with the unchanged proxy source rules. Keep official-server qualification separate from webhook replay.

### Pass criteria

- Legacy controls and the selected optional alias lane preserve private scope, distinct registration authentication and exact action counts.

### Fail criteria

- An alias changes authorization, a legacy installation stops working, one token authorizes another trigger, or wrong-scope/replayed inputs call a backend.

### Blocked criteria

- The private proxy, original registrations, selected alias registrations or isolated Mattermost session fixtures are unavailable.

### Evidence

- Exact builds, selected lane, sanitized registration names, private response types, rejection reasons, matched session/approval IDs and backend counts. No token values, response URLs or prompt bodies.

### Cleanup

- Settle held fixture work before stopping the proxy, then remove only fixture registrations, tokens and state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
