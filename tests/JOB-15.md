---
type: "Soulsteads Test Case"
title: "JOB-15: Backup, upgrade, restore"
description: "Executable Soulsteads test case JOB-15."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-15"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 67
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-14"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-15: Backup, upgrade, restore

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-14](JOB-14.md)

**User job:** Upgrade without losing team state.

### Steps

1. Record versions/state.
2. Back up Workboard, Forge, Skillstore, Home, Gateway, Manager.
3. Upgrade and rerun smoke journey.
4. Restore/rollback and verify.

### Pass criteria

- Backup/restore receipts and version labels clear; state survives.

### Fail criteria

- Release/main truth unclear; restore untested or silent data loss.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
