---
type: "Soulsteads Test Case"
title: "HARN-BG-02: Bind approval, correction and interruption to the active run"
description: "Executable Soulsteads test case HARN-BG-02."
tags: ["soulsteads", "test-case", "35-harness-background", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-BG-02"
x-soulsteads-source: "journeys/35-harness-background.md"
x-soulsteads-phase: "35-harness-background"
x-soulsteads-order: 282
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture operator and independent reviewer who decides each displayed write."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "provider"], "required_receipts": ["approved-model-destination", "held-approval", "independent-effect-counter", "interruption-recovery"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "model-runtime"], "variant_is_lane": true}
x-soulsteads-variants: ["local", "provider"]
---

# HARN-BG-02: Bind approval, correction and interruption to the active run

Source: [journeys/35-harness-background.md](../journeys/35-harness-background.md)

**User job:** Review a proposed write, steer only the intended live task, and reconcile cancellation or worker loss without replaying an uncertain effect.

**Products:** Harness

**Role:** Fixture operator and independent reviewer who decides each displayed write.

**Human gate:** true (review each exact operation and any hosted destination before action).

**Automation class:** cli

**Severity:** P0

**Variants:** local, provider

### Preconditions / fixtures

- Use a private native profile with only the required file grants and `write_file` set to ask, a disposable workspace and two isolated tasks. Use a controlled provider/relay for held permission, worker-loss and effect counters; qualify real-model behavior separately on the selected lane.
- Prepare a harmless synthetic output, independent pre/post hashes and a uniquely identifiable correction. The controlled stop targets only the test worker and records any in-flight effect.

### Steps

1. Start the first task and wait for a proposed write. Inspect `status --review` and record its task, run, attempt, operation and review request without exposing its contents.
2. Attempt a mismatched task or stale review request, then submit one decision for the exact current proposal and attempt to reuse or contradict it.
3. On a separate held proposal, queue a correction for the live task and query `steer-status`. Deny the original proposal if the correction changes it, then wait for the next eligible model boundary.
4. Inspect the correction's final status and model input or journal evidence; attempt to steer the finished task and query the old follow-up against a different run in the same session.
5. On an isolated held task, cancel and inspect the terminal state and actual file. On another, terminate only the worker during an identified operation and inspect the journal and actual effects before acknowledging any interrupted attempt.
6. Reconcile any unknown effect explicitly through the documented foreground recovery, then start a deliberate continuation in the same session and compare new task/run IDs, grants and file hashes.

### Expected results

1. Review displays the complete intended operation and its bound request; an undisplayable proposal is refused rather than silently approved.
2. Wrong or stale codes cannot authorize the write; one decision wins for the exact request and cannot be reused.
3. Steering returns a follow-up ID and initially reports its actual state. It does not alter an already pending tool approval; denial prevents that operation.
4. Injection is evidenced once at an eligible boundary, or an undelivered correction is reported honestly. Finished tasks and unrelated runs refuse stale steering or follow-up lookup.
5. Cancellation is cooperative and does not imply rollback. Worker loss is reported as interrupted or uncertain where applicable; actual effects and the journal are inspected without automatic replay.
6. Recovery explicitly addresses each unknown attempt before continuation; the new task and run are distinct, preserve session identity and grants, and do not repeat an already applied write.

### Negative / recovery cases

- A blank or oversized correction and a changed pending action are refused or require a fresh review. Verify no new write, then submit only a valid current decision.

### Pass criteria

- Exact decision binding, correction state, cancellation and interruption are evidenced independently; unknown effects are reconciled before deliberate continuation.

### Fail criteria

- Stale or cross-task approval executes, steering silently changes a pending action, or recovery automatically repeats an uncertain mutation.

### Blocked criteria

- A controllable held operation, exact reviewer decision, approved model destination or isolated worker is unavailable.

### Evidence

- Sanitized task/run/attempt relationships, decision and follow-up states, independent effect counts and before/after file digests. Keep review codes, prompt text and raw journal private.

### Cleanup

- Stop only test workers and relay and remove their isolated home and synthetic workspace after evidence is secured.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
