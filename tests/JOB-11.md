---
type: "Soulsteads Test Case"
title: "JOB-11: Docs/dependency drift checker"
description: "Executable Soulsteads test case JOB-11."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-11"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 63
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-10"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-11: Docs/dependency drift checker

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-10](JOB-10.md)

**User job:** Detect drift and propose reviewed fix.

### Steps

1. Scheduled checker compares docs/code/deps.
2. Creates issue with evidence.
3. Agent proposes patch; reviewer approves.
4. PR/comment through scoped Gateway.

### Pass criteria

- Drift evidence, tests, reviewer decision linked.

### Fail criteria

- Checker creates noise without evidence or owner.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
