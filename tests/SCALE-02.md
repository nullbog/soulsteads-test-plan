---
type: "Soulsteads Test Case"
title: "SCALE-02: Long-running job"
description: "Executable Soulsteads test case SCALE-02."
tags: ["soulsteads", "test-case", "15-scale-and-concurrency", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SCALE-02"
x-soulsteads-source: "journeys/15-scale-and-concurrency.md"
x-soulsteads-phase: "15-scale-and-concurrency"
x-soulsteads-order: 77
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["SCALE-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Harness", "Forge", "Messaging"]
x-soulsteads-role: "Long-running fixture job owner"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SCALE-02: Long-running job

Source: [journeys/15-scale-and-concurrency.md](../journeys/15-scale-and-concurrency.md)

Depends on: [SCALE-01](SCALE-01.md)

**User job:** Monitor work over hours

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Forge, Messaging

**Role:** Long-running fixture job owner

**Severity:** P1

### Preconditions / fixtures

- Actual supported agent or Forge workflow using predetermined benign local steps, visible progress and defined bounded test duration; no outside effects.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Start known-duration fixture job and record run/session identity, expected stages and start time.
2. Observe progress, current owner or known waiting state across multiple intervals without repeatedly prompting.
3. Close/reload UI or briefly disconnect only test client; reopen same task and verify state continuity or documented recovery.
4. On separate fixture run use ordinary cancel control with explicit permission; observe final state and determine what completed before cancel.
5. Allow baseline run to finish and verify actual result, receipt and durable history; repeat phone status view where available.

### Expected results

1. The initial record has one durable ID, a start time and the expected first stage.
2. Progress, owner or waiting reason remains visible between observations. Repeated inspection creates no extra run.
3. Reopening resolves the same job, with completed stages retained and a current state or an explicit recovery action.
4. The cancellation receipt belongs to the separate run. Its history distinguishes completed effects from stages that never started.
5. The baseline run reaches its expected terminal state exactly once. Its artifact and receipt remain accessible after refresh and show the same ID on each tested device.

### Negative / recovery cases

- Reload during a known slow step. The UI reconnects to the original run and shows the eventual outcome without submitting a second job.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Task identity and last update or explicit unknown state visible over duration
- Reconnect does not duplicate task or lose accessible evidence within documented persistence contract
- Cancel outcome and completed outcome separately proven, with partial work labelled

### Fail criteria

- Stalled task looks complete or no state/recovery shown
- Unsafe/unexplained cancellation, duplicate job or missing result
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Progress timestamps, run IDs, sample physical/emulated mobile state, reconnect and cancel receipts, final local report.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
