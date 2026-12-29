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
x-soulsteads-products: ["Messaging", "Chat Connector", "Telegram"]
x-soulsteads-role: "Telegram bot owner and permitted test sender"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHATAPP-01: Telegram flagship setup

Source: [journeys/18-chat-app-integration.md](../journeys/18-chat-app-integration.md)

**User job:** Chat with coding agent from Telegram

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Messaging, Chat Connector, Telegram

**Role:** Telegram bot owner and permitted test sender

**Severity:** P0

### Preconditions / fixtures

- Dedicated approved Telegram test bot and private allowed fixture user, actual Messaging published/source build and harmless backend.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Telegram setup guidance and choose test connector in actual Workspace UI or CLI; record required fields and allowlist semantics
2. Provide fixture credentials privately through supported flow; verify save vs live connected status and real restart requirement
3. From official Telegram client send unique harmless question; observe exactly one reply to same private conversation and correlated web transcript
4. Send a supported small fixture attachment and long formatted reply; inspect actual client spacing/formatting and visible tool status where enabled
5. Use documented stop or explicit benign local approval fixture when supported, verify outcome; reconnect or refresh and send another harmless message

### Expected results

1. The user can identify the bot credential, permitted user or chat IDs and what happens when no allowed target is selected.
2. The saved form hides the credential and distinguishes saved settings from a running listener. Any restart instruction is explicit.
3. Exactly one bot reply appears in the originating private chat. Its correlation marker matches one authorized Workspace turn.
4. The supported attachment opens correctly. Long text retains its order and readable formatting, and displayed tool states match the turn.
5. Stop or the fixture decision reaches its documented terminal state. After reconnect the new message receives one reply without replaying the first.

### Negative / recovery cases

- Temporarily disconnect the fixture delivery path, then restore it. The same test chat receives exactly one new reply with no leaked token.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Actual official app first reply correlates to test user/thread, not simulator
- Configuration status, required fields and connection/recovery understandable and secrets hidden
- Supported stop/attachment/format capability observed and unsupported actions explicit

### Fail criteria

- Saved credential claimed connected without reply, wrong target, duplicate or lost delivery, token exposed or silent config refusal
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Actual Telegram capture redacted, correlation IDs, config/status transitions and second reply.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
