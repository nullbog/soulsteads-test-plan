---
type: "Soulsteads Test Case"
title: "CHATAPP-05: Chat failure recovery"
description: "Executable Soulsteads test case CHATAPP-05."
tags: ["soulsteads", "test-case", "chat", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CHATAPP-05"
x-soulsteads-source: "journeys/18-chat-app-integration.md"
x-soulsteads-phase: "chat"
x-soulsteads-order: 92
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CHATAPP-04"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-products: ["Messaging", "Chat Connector and chosen provider"]
x-soulsteads-role: "Provider operator and authorized sender"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHATAPP-05: Chat failure recovery

Source: [journeys/18-chat-app-integration.md](../journeys/18-chat-app-integration.md)

Depends on: [CHATAPP-04](CHATAPP-04.md)

**User job:** Recover from disconnect/tool failure

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Messaging, Chat Connector and chosen provider

**Role:** Provider operator and authorized sender

**Severity:** P0

### Preconditions / fixtures

- Actual supported connector, ordinary private test conversation, unique fixture prompt and controllable local test backend; no production credential rotation.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Send baseline harmless message and record exactly one reply and transcript ID
2. Stop/disconnect only test backend or approved connector fixture; send another unique harmless message
3. Observe visible status/reason and whether queued, failed or retryable; never infer delivery from client sent indicator
4. Restore fixture and use documented retry/resume or cancel; compare whether original message is completed or explicitly not delivered
5. Send new unique question; verify one correct reply, no duplicate replay and original transcript preserved

### Expected results

1. There is one delivered reply and one matching record for the baseline marker.
2. The second message has a separate marker and no false completion while the fixture is unavailable.
3. The product distinguishes queued, retryable and failed states and identifies the affected backend or connector.
4. The selected recovery action accounts for the second message exactly once or leaves an explicit undelivered or cancelled result.
5. The fresh question gets one reply, earlier entries remain in history and there are no unsolicited duplicates.

### Negative / recovery cases

- Pause the fixture provider, reconnect and send a distinct follow-up. The reply remains in the same conversation with no duplicate effect from the earlier event.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Connection and backend failure distinction clear, user knows actual retry/cancel behavior
- Recovery restores actual first reply and prior transcript
- Duplicate, unknown or undelivered state remains visible rather than silently dropped

### Fail criteria

- Endless waiting, phantom response, duplicate replay or wrong channel after reconnect
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Baseline/outage/recovery official-client and web status, correlation IDs and exact receipt counts.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
