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
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-07"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-08: Scheduled recurring work

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-07](JOB-07.md)

**User job:** Run readiness/checker workflows on schedule.

### Steps

1. Choose/create workflow.
2. Set schedule/timezone and check timing.
3. Observe run evidence and failure escalation.
4. Pause/resume/delete.

### Pass criteria

- Next due local time, run output, failure owner clear.

### Fail criteria

- First workflow hidden; schedule state/time confusing.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
