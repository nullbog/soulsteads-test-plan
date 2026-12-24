---
type: "Soulsteads Test Case"
title: "JOB-07: Shared skill governance"
description: "Executable Soulsteads test case JOB-07."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-07"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 59
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-06"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-07: Shared skill governance

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-06](JOB-06.md)

**User job:** Review, version, install, and rollback team skills.

### Steps

1. Submit skill.
2. Reviewer inspects diff/provenance and approves.
3. Install pinned version into Home.
4. Use in job; rollback bad version.

### Pass criteria

- Version/digest/reviewer/receipt/rollback visible.

### Fail criteria

- Skill affects work without provenance or guided install.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
