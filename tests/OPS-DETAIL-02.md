---
type: "Soulsteads Test Case"
title: "OPS-DETAIL-02: Backup restore drill"
description: "Executable Soulsteads test case OPS-DETAIL-02."
tags: ["soulsteads", "test-case", "26-upgrade-backup-observability", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "OPS-DETAIL-02"
x-soulsteads-source: "journeys/26-upgrade-backup-observability.md"
x-soulsteads-phase: "26-upgrade-backup-observability"
x-soulsteads-order: 165
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["OPS-DETAIL-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# OPS-DETAIL-02: Backup restore drill

Source: [journeys/26-upgrade-backup-observability.md](../journeys/26-upgrade-backup-observability.md)

Depends on: [OPS-DETAIL-01](OPS-DETAIL-01.md)

**User job:** Recover team state

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Backup all products
2. Delete disposable state
3. Restore
4. Run smoke jobs

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Restore verified by jobs

### Fail criteria

- Backup unusable

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
