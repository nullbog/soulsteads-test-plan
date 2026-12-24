---
type: "Soulsteads Test Case"
title: "JOB-06: Scoped external action"
description: "Executable Soulsteads test case JOB-06."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-06"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 58
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-05"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-06: Scoped external action

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-05](JOB-05.md)

**User job:** Let agent act externally within bounds.

### Steps

1. Define Gateway route/policy.
2. Issue scoped worker key.
3. Auto-run routine action; approve sensitive exact request; revoke key.

### Pass criteria

- Approval rows distinguishable; audit shows decision/consumption/failure category.
- Provider secret never reaches agent.

### Fail criteria

- Identical approvals, silent cancel, empty 502, broad credential sharing.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
