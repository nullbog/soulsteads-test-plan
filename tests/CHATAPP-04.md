---
type: "Soulsteads Test Case"
title: "CHATAPP-04: Chat approval and escalation"
description: "Executable Soulsteads test case CHATAPP-04."
tags: ["soulsteads", "test-case", "chat", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CHATAPP-04"
x-soulsteads-source: "journeys/18-chat-app-integration.md"
x-soulsteads-phase: "chat"
x-soulsteads-order: 91
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CHATAPP-03"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-products: ["Messaging", "Chat Connector", "Gateway"]
x-soulsteads-role: "Requesting worker and designated approver"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHATAPP-04: Chat approval and escalation

Source: [journeys/18-chat-app-integration.md](../journeys/18-chat-app-integration.md)

Depends on: [CHATAPP-03](CHATAPP-03.md)

**User job:** Decide from chat without losing audit

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Messaging, Chat Connector, Gateway

**Role:** Requesting worker and designated approver

**Severity:** P0

### Preconditions / fixtures

- Authorized dedicated chat client and actual local Gateway mock fixture, harmless pending decision with exact synthetic destination; no real external action.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. From official client request benign task requiring preapproved synthetic decision in local fixture; capture pending context and object ID
2. Open prompt/menu or link to native decision view, inspect exact action, fixture destination, expiry and role
3. Cancel or deny a fixture request, verify no effect and denial visible in chat/native record
4. For separate fixture request explicitly approve only declared harmless operation, confirm one expected local result and correct chat update
5. Open durable native audit or Workboard reference by exact ID, compare decision/result; repeat mobile where available

### Expected results

1. The chat shows one pending decision and enough context to identify the exact local request.
2. The decision screen identifies the same object, destination, requested action, expiry and deciding role.
3. The denied request stays denied after refresh. The local target remains unchanged and both surfaces show the disposition.
4. The second request produces one authorized local effect and one matching update in the original conversation.
5. The decision, result and native reference agree on the ID and actor. The mobile record, where available, resolves to the same decision.

### Negative / recovery cases

- Decline one local mock action. The chat records the decision and no write receipt is created for that request.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Chat decision references precise benign fixture object/action and current actor
- Cancel/deny no effect; approved fixture has one observed result
- Native audit and chat state agree; expired/unsupported chat path explained

### Fail criteria

- Ambiguous approval or wrong actor, unapproved effect, duplicate operation, lost correlation or secret shown
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Prompt and deny/approved records, fixture local receipt count, native audit ID and actual client capture.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
