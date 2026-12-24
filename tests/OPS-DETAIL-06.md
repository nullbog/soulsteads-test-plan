---
type: "Soulsteads Test Case"
title: "OPS-DETAIL-06: Data retention and deletion"
description: "Executable Soulsteads test case OPS-DETAIL-06."
tags: ["soulsteads", "test-case", "26-upgrade-backup-observability", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "OPS-DETAIL-06"
x-soulsteads-source: "journeys/26-upgrade-backup-observability.md"
x-soulsteads-phase: "26-upgrade-backup-observability"
x-soulsteads-order: 169
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["OPS-DETAIL-05"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# OPS-DETAIL-06: Data retention and deletion

Source: [journeys/26-upgrade-backup-observability.md](../journeys/26-upgrade-backup-observability.md)

Depends on: [OPS-DETAIL-05](OPS-DETAIL-05.md)

**User job:** Control team data

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Export/delete user/project/skill/run
2. Check backups/audit
3. Verify access revoked

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Deletion scope explicit

### Fail criteria

- Ghost access/data

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
