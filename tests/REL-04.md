---
type: "Soulsteads Test Case"
title: "REL-04: Duplicate trigger/idempotency"
description: "Executable Soulsteads test case REL-04."
tags: ["soulsteads", "test-case", "14-reliability-and-recovery", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "REL-04"
x-soulsteads-source: "journeys/14-reliability-and-recovery.md"
x-soulsteads-phase: "14-reliability-and-recovery"
x-soulsteads-order: 75
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["REL-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Forge", "Messaging", "Workboard"]
x-soulsteads-role: "Fixture trigger operator and independent observer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# REL-04: Duplicate trigger/idempotency

Source: [journeys/14-reliability-and-recovery.md](../journeys/14-reliability-and-recovery.md)

Depends on: [REL-03](REL-03.md)

**User job:** Avoid duplicate jobs/actions

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Forge, Messaging, Workboard

**Role:** Fixture trigger operator and independent observer

**Severity:** P0

### Preconditions / fixtures

- Isolated supported Forge, Workboard and optional local-only Gateway benign fixture; ordinary documented duplicate/retry behavior and uniquely designated fixture operation, no outside effects.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record available documented retry/idempotency behavior and create one harmless fixture request.
2. Complete normal supported action and capture operation receipt and number of resulting records.
3. Use the ordinary documented retry or repeated submission path for the same test operation; record visible status.
4. Refresh owning product and compare resulting issue/run/decision records against the original receipt and expected documented behavior.
5. If product allows distinct repeat action, run separately labelled benign control to distinguish intended repeat from duplicate.

### Expected results

1. The fixture has one operation identity, one target, a defined retry policy and a recorded initial effect count.
2. One effect and one traceable operation receipt appear on the intended target.
3. Retry reports the prior result, in-progress state or documented duplicate refusal. It does not imply a fresh success without a new operation.
4. The owning store still has the documented effect count. Each retry observation can be linked to the original operation.
5. A deliberately distinct operation receives its own identity and one additional effect. The original retry count is unchanged.

### Negative / recovery cases

- Redeliver a fixture event once within the documented deduplication window. The receipt and output counts remain one and a distinct new event still runs.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Same-operation retry is clearly reported or has documented safe result
- Visible records and receipts agree with actual benign fixture outcome
- Distinct intended repetition not confused with accidental duplicate

### Fail criteria

- Silent unintended duplicate record/effect
- Product indicates suppressed/completed retry without corresponding truthful state
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Original and retry receipt IDs, resulting count, timestamped UI status and separately labelled repeat control.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
