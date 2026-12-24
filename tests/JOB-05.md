---
type: "Soulsteads Test Case"
title: "JOB-05: Issue triage"
description: "Executable Soulsteads test case JOB-05."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-05"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 57
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-04"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-05: Issue triage

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-04](JOB-04.md)

**User job:** Label, dedupe, reproduce, and draft maintainer response.

### Steps

1. New issue triggers triage.
2. Agent summarizes, labels, links duplicates, attaches repro evidence.
3. Maintainer approves reply/closure.

### Pass criteria

- Rationale/evidence visible; maintainer decision recorded.

### Fail criteria

- Agent closes/replies without approval or rationale.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
