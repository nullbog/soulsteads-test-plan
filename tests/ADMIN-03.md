---
type: "Soulsteads Test Case"
title: "ADMIN-03: Upgrade/rollback drill"
description: "Executable Soulsteads test case ADMIN-03."
tags: ["soulsteads", "test-case", "16-admin-lifecycle", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ADMIN-03"
x-soulsteads-source: "journeys/16-admin-lifecycle.md"
x-soulsteads-phase: "16-admin-lifecycle"
x-soulsteads-order: 81
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["ADMIN-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ADMIN-03: Upgrade/rollback drill

Source: [journeys/16-admin-lifecycle.md](../journeys/16-admin-lifecycle.md)

Depends on: [ADMIN-02](ADMIN-02.md)

**User job:** Upgrade without breaking jobs

### Steps

1. Record versions
2. Upgrade one product
3. Rerun JOB smoke
4. Rollback

### Pass criteria

- Version matrix and compatibility clear

### Fail criteria

- Docs/release/main mismatch breaks journey

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
