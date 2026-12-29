---
type: "Soulsteads Test Case"
title: "HARN-ROLE-02: Observe a named child and deliver a correction to its exact live handle"
description: "Executable Soulsteads test case HARN-ROLE-02."
tags: ["soulsteads", "test-case", "38-harness-route-and-recoverable-controls", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-ROLE-02"
x-soulsteads-source: "journeys/38-harness-route-and-recoverable-controls.md"
x-soulsteads-phase: "38-harness-route-and-recoverable-controls"
x-soulsteads-order: 304
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Harness operator and independent evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["held-child-and-foreign-handle-fixtures", "independent-activity-and-correction-evidence", "process-loss-fixture"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness"]}
x-soulsteads-variants: ["synthetic"]
---

# HARN-ROLE-02: Observe a named child and deliver a correction to its exact live handle

Source: [journeys/38-harness-route-and-recoverable-controls.md](../journeys/38-harness-route-and-recoverable-controls.md)

**User job:** Review child progress or steer work in flight while preserving ownership and the shared budget.

**Products:** Harness

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** synthetic

### Preconditions / fixtures

- A held synthetic child with one auditable tool effect, foreign session/handle, request counters and a process-loss boundary.

### Steps

1. Start a named child with `child_start` and hold its provider. Read `child_status` and use a short `child_wait`. Compare role, pending state and activity with the fixture.
2. Use `steer --child` with the owning parent session and exact live handle. Try another session, another handle and a second correction after termination. Check the next child request and the steering receipt.
3. Release the child, join and inspect its bounded result with `children`. In a separate run interrupt a pending child and inspect after process loss.
4. During a separate held run, submit a correction before the child reaches its next checkpoint. Watch the parent and child request boundaries and read the correction receipt after release.

### Expected results

1. The handle reports the selected role and live model-reply, tool-attempt and tool-result counts. A timeout reports pending. Parent stream events carry no child transcript or tool output.
2. Only the intended live child receives the scoped correction at its supported checkpoint. The receipt distinguishes enqueue and applied outcomes. Foreign and terminal targets are rejected.
3. Terminal counts match completed model and tool activity, the result and artifact belong to the same child, and interruption preserves durable charges and refusal to replay uncertain effects.
4. An enqueued correction provides no applied claim until the child consumes it at its checkpoint. The parent and any sibling receive no substituted text.

### Negative / recovery cases

- Try a mismatched role or attempt in a copied journal, a changed policy and a missing child. Inspection must not attach the requested child to that evidence or dispatch a recovery run.

### Pass criteria

- The reports follow the fixture counts, the correction reaches its exact child, and process loss leaves independent evidence available for read-only inspection.

### Fail criteria

- The handle reports another child’s progress, exposes child content through the event counter, treats an enqueue as applied or resumes an uncertain effect.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Live and terminal activity, masked parent/child/handle and attempt IDs, correction receipt, request counts and effect evidence.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
