---
type: "Soulsteads Test Case"
title: "JOB-04: Release readiness board"
description: "Executable Soulsteads test case JOB-04."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-04"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 56
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-04: Release readiness board

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-03](JOB-03.md)

**User job:** Prepare release with checklist, workflow, approvals, blockers.

### Steps

1. Create release issue/board.
2. Assign reviewed checklist skill.
3. Run/schedule Forge readiness.
4. Approve sensitive Gateway checks.
5. Record go/no-go decision.

### Pass criteria

- Checklist, run, blockers, approvals, decision agree across products.

### Fail criteria

- Team manually reconciles Forge/Workboard/Gateway state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
