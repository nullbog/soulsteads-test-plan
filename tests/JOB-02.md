---
type: "Soulsteads Test Case"
title: "JOB-02: Shared board for team agents"
description: "Executable Soulsteads test case JOB-02."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-02"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 54
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-02: Shared board for team agents

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-01](JOB-01.md)

**User job:** Coordinate humans/agents on shared work.

### Steps

1. Create project/sprint.
2. Register worker/reviewer and issue keys.
3. Create issue with criteria; claim, submit evidence, review, Done.

### Pass criteria

- Owner/worker/reviewer/next actor/lease/evidence/metrics clear.
- Registration/key issuance is guided.

### Fail criteria

- CLI/local-operator discovery required; approved work looks unfinished.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
