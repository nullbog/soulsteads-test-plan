---
type: "Soulsteads Test Case"
title: "JOB-13: Operate agents across machines"
description: "Executable Soulsteads test case JOB-13."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-13"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 65
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-12"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-13: Operate agents across machines

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-12](JOB-12.md)

**User job:** See and fix suite health from Manager.

### Steps

1. Register resources/apps.
2. Break path/service/app URL.
3. Follow finding to fix.
4. Open native apps.

### Pass criteria

- Reachable/observed/controlled/needs-setup consistent with fix links.
- Setup generates valid policy.

### Fail criteria

- Health pages contradict; setup invalid; sign-in handoff unexplained.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
