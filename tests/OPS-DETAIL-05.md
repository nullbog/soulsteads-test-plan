---
type: "Soulsteads Test Case"
title: "OPS-DETAIL-05: Chaos and partial failure"
description: "Executable Soulsteads test case OPS-DETAIL-05."
tags: ["soulsteads", "test-case", "26-upgrade-backup-observability", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "OPS-DETAIL-05"
x-soulsteads-source: "journeys/26-upgrade-backup-observability.md"
x-soulsteads-phase: "26-upgrade-backup-observability"
x-soulsteads-order: 168
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["OPS-DETAIL-04"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard", "Messaging", "Forge", "Gateway", "Skillstore", "Model Router"]
x-soulsteads-role: "Operator isolating an approved dependency interruption on disposable services"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# OPS-DETAIL-05: Chaos and partial failure

Source: [journeys/26-upgrade-backup-observability.md](../journeys/26-upgrade-backup-observability.md)

Depends on: [OPS-DETAIL-04](OPS-DETAIL-04.md)

**User job:** Degrade gracefully

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Workboard, Messaging, Forge, Gateway, Skillstore, Model Router

**Role:** Operator isolating an approved dependency interruption on disposable services

**Severity:** P0

### Preconditions / fixtures

- Isolated supported suite with one harmless workflow and planned temporary loss of one local fixture dependency at a time; explicit approval for controlled test lifecycle changes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Establish successful baseline and record fixture task/queue identities and persisted record.
2. Pause one designated disposable dependency using documented lifecycle controls, not production services.
3. Observe product status and clear explanation; check unaffected fixture product and record pending work state.
4. Restore dependency with supported restart, verify documented recovery/queue behavior and compare original object identity.
5. Complete or explicitly abandon harmless pending fixture according to supported recovery, then repeat independently for another dependency if authorized.

### Expected results

1. The normal run completes, and the task, queue, stored object and baseline evidence share stable fixture identities.
2. Only the designated disposable dependency changes lifecycle state, as shown by its documented status or control output.
3. Dependent work shows its exact pending or failure state and useful recovery guidance, while the independent fixture produces its expected result.
4. Restoration updates the dependency's health and applies the documented queue behavior to the same original task or object.
5. The pending task reaches its supported terminal state or is explicitly abandoned with durable evidence. Any additional authorized exercise has its own independent baseline.

### Negative / recovery cases

- During a designated fixture dependency stop, check that the affected operation exposes its pending or failed state and an independent fixture still completes. After restart, reconcile the original object ID and all pending work.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Partial failure is visible and does not assert healthy/finished state
- Recovery guidance matches actual supported service contract
- Recovered or unresolved task and durable evidence accounted for; no silent loss

### Fail criteria

- Corrupt/missing fixture state or duplicate completion
- Unsafe recovery instruction or unrelated product state unexpectedly affected
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-dependency baseline/outage/recovery timeline, queue and object IDs, harmless result or explicit unresolved state.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
