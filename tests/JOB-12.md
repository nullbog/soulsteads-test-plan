---
type: "Soulsteads Test Case"
title: "JOB-12: Persistent report workspace"
description: "Executable Soulsteads test case JOB-12."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-12"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 64
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-11"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-12: Persistent report workspace

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-11](JOB-11.md)

**User job:** Agent creates report retrievable tomorrow.

### Steps

1. Import inputs to Computer workspace.
2. Agent creates report.
3. Stop/restart workspace.
4. Human opens viewer, takes control, hands back, exports artifact.

### Pass criteria

- Files persist; control owner explicit; viewer key private/session-bound.

### Fail criteria

- Report lost with chat/session; control handoff silent.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
