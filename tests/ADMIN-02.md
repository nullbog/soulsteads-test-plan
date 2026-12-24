---
type: "Soulsteads Test Case"
title: "ADMIN-02: Backup/restore drill"
description: "Executable Soulsteads test case ADMIN-02."
tags: ["soulsteads", "test-case", "16-admin-lifecycle", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ADMIN-02"
x-soulsteads-source: "journeys/16-admin-lifecycle.md"
x-soulsteads-phase: "16-admin-lifecycle"
x-soulsteads-order: 80
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["ADMIN-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ADMIN-02: Backup/restore drill

Source: [journeys/16-admin-lifecycle.md](../journeys/16-admin-lifecycle.md)

Depends on: [ADMIN-01](ADMIN-01.md)

**User job:** Restore state after loss

### Steps

1. Backup all state
2. Delete disposable copy
3. Restore and rerun smoke

### Pass criteria

- State/evidence survive
- Restore receipt clear

### Fail criteria

- Silent data loss

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
