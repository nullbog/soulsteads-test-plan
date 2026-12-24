---
type: "Soulsteads Test Case"
title: "JOB-09: Support draft with human send"
description: "Executable Soulsteads test case JOB-09."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-09"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 61
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-08"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-09: Support draft with human send

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-08](JOB-08.md)

**User job:** Draft customer replies safely.

### Steps

1. Ticket enters queue.
2. Agent drafts with reviewed skill/sources.
3. Human edits/approves/sends.
4. Outcome recorded.

### Pass criteria

- Draft sources/confidence/edit history/sent receipt visible.

### Fail criteria

- Agent sends customer message without approval.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
