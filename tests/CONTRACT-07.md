---
type: "Soulsteads Test Case"
title: "CONTRACT-07: Messaging connector contract"
description: "Executable Soulsteads test case CONTRACT-07."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-07"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 162
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CONTRACT-06"]
x-soulsteads-evidence: ["api-response", "log", "observed-result"]
x-soulsteads-products: ["Messaging", "Chat Connector", "Harness"]
x-soulsteads-role: "Fixture conversation user and operator controlling the disposable backend"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-07: Messaging connector contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-06](CONTRACT-06.md)

**User job:** Bridge chat safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Messaging, Chat Connector, Harness

**Role:** Fixture conversation user and operator controlling the disposable backend

**Severity:** P1

### Preconditions / fixtures

- Actual supported Messaging local connector fixture, two isolated synthetic identities/conversations, deterministic benign model response; no official provider assumed.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Inspect documented channel/identity mapping and choose fixture conversation and backend; record supported delivery lane.
2. Send unique harmless message via ordinary supported test interface and observe one corresponding reply, with correlation IDs and retained transcript.
3. Exercise documented local mock approval if supported, recording exact prompt, actor and resulting fixture status; otherwise label unavailable.
4. Stop or disconnect only disposable fixture backend using normal controls; send a distinct harmless message and observe delivery/error state.
5. Restore service and follow documented retry/cancel behavior; send a fresh message, compare transcript and receipt counts and separate fixture from real provider evidence.

### Expected results

1. The fixture mapping identifies the intended conversation, channel identity, backend and documented delivery lane.
2. The unique message produces one corresponding reply in that conversation, with matching correlation evidence and retained transcript.
3. The mock approval, when supported, shows its exact prompt, fixture actor and actual result. An unavailable approval lane is identified explicitly.
4. The distinct message during the outage appears with the documented delivery, pending or error state for that fixture.
5. After normal recovery the fresh message produces its expected reply without duplicate receipts, and the evidence keeps fixture activity separate from real provider qualification.

### Negative / recovery cases

- Disconnect only the selected disposable backend and send one distinguishable message. The transcript gives its actual pending or failure state. After restore, a fresh message receives one correlated reply.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Message and response correlate to intended conversation and identity.
- Delivery and mock approval state identify actual outcome, not merely saved configuration.
- Recovery retains transcript and correct correlation without unexpected duplicate.

### Fail criteria

- Lost/duplicated message, wrong conversation identity or ambiguous delivery.
- Local connector simulation falsely described as proof of real provider delivery.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Build, test interface, harmless correlation IDs and redacted transcript, outage/recovery status, receipt counts.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
