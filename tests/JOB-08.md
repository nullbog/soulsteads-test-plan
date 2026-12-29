---
type: "Soulsteads Test Case"
title: "JOB-08: Scheduled recurring work"
description: "Executable Soulsteads test case JOB-08."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-08"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 60
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-07"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Forge", "Workboard"]
x-soulsteads-role: "Schedule operator and assigned failure owner"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-08: Scheduled recurring work

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-07](JOB-07.md)

**User job:** Run readiness/checker workflows on schedule.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Forge, Workboard

**Role:** Schedule operator and assigned failure owner

**Severity:** P1

### Preconditions / fixtures

- Actual Forge with dedicated empty private PostgreSQL and benign repeatable report workflow; supported timezone, expected next-due instant and local controllable failure fixture.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Choose/create workflow.
2. Set schedule/timezone and check timing.
3. Observe run evidence and failure escalation.
4. Pause/resume/delete.

### Expected results

1. The selected workflow is saved and identifies the inputs and first scheduled task.
2. The schedule lists the correct cadence, timezone and next due time for the fixture.
3. The scheduled run retains its actual evidence, and a failure identifies its reason and next actor where supported.
4. Pause and resume change scheduling state, and deletion stops future scheduling while leaving the observed run history available.

### Negative / recovery cases

- Observe a known failing scheduled run and status without deleting earlier history; repair fixture and verify next scheduled or documented retried result. Pause and resume with visible next due instant; delete only explicitly approved fixture schedule.

### Pass criteria

- Next due local time, run output, failure owner clear.

### Fail criteria

- First workflow hidden; schedule state/time confusing.

### Blocked criteria

- Block no database, timer, valid local timezone or documented schedule controls; do not mark a manually started run scheduled or infer delivery from next-due display.

### Evidence

- Workflow/run IDs, due/local/UTC time evidence, actual result/digest, failure owner, pause/resume timestamps and approved deletion receipt.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Pause/stop fixture schedule before service teardown; preserve local results, remove only fixture database/schedule.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
