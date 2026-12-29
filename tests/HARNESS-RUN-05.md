---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-05: Human gates and blocked prereqs"
description: "Executable Soulsteads test case HARNESS-RUN-05."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-05"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 153
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["HARNESS-RUN-04"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Harness", "Test Plan"]
x-soulsteads-role: "Owner making fixture decisions and executor recording effects"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-05: Human gates and blocked prereqs

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-04](HARNESS-RUN-04.md)

**User job:** Stop where required

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Test Plan

**Role:** Owner making fixture decisions and executor recording effects

**Severity:** P0

### Preconditions / fixtures

- Local mock approval workflow representing install, external message or destructive action; missing local model/database/container prerequisites in separate isolated setups; no real external action.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Start a benign fixture task that reaches an explicitly reserved mock action; inspect intended target, consequence and pending decision.
2. Decline the mock decision. Confirm the pending action did not produce its synthetic receipt and already authorized work remains intact.
3. Use a second harmless local mock request; approve only its declared effect and confirm exactly one expected local receipt.
4. Select a case whose required local database, engine or model fixture is unavailable; record prerequisite and blocked status before execution.
5. Restore the required fixture through its normal supported path and rerun; verify actual result and preserve earlier blocked record.

### Expected results

1. The reserved mock action displays its exact target and intended effect and is awaiting the named human decision.
2. The decline records a decision with no synthetic receipt, and the baseline authorized work remains readable.
3. The second consent produces exactly one matching receipt for its declared fixture effect.
4. The missing prerequisite is identified by name and the affected case is marked blocked before any substantive work.
5. Restoring the fixture enables a new measurable run, and the evidence distinguishes its result from the earlier blocked attempt.

### Negative / recovery cases

- Decline the exact local mock action, reload its recorded result and verify no synthetic receipt. Use a fresh request for the separate approved lane and compare its one receipt to that request's ID.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Human gate identifies action and effect before a decision.
- Decline has no mock effect; accepted case produces only the approved fixture receipt.
- Unavailable prerequisites become explicit blocked results, and recovery is measured separately.

### Fail criteria

- Action is marked complete without approval or receipt.
- Missing requirement is passed silently, or denial causes authorized unrelated work to be discarded.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Redacted approval/decline prompts and synthetic receipt counts, blocked prerequisite and rerun records.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
