---
type: "Soulsteads Test Case"
title: "JOB-10: Incident evidence and remediation approval"
description: "Executable Soulsteads test case JOB-10."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-10"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 62
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-09"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-10: Incident evidence and remediation approval

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-09](JOB-09.md)

**User job:** Collect incident evidence and approve safe remediation.

### Steps

1. Alert creates incident task.
2. Agent collects scoped status/logs/artifacts.
3. Human approves remediation.
4. Export timeline/audit.

### Pass criteria

- Timeline, approved actions, artifacts, final decision exportable.

### Fail criteria

- Prod action without exact approval or audit export.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
