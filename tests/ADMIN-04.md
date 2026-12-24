---
type: "Soulsteads Test Case"
title: "ADMIN-04: Audit export"
description: "Executable Soulsteads test case ADMIN-04."
tags: ["soulsteads", "test-case", "16-admin-lifecycle", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ADMIN-04"
x-soulsteads-source: "journeys/16-admin-lifecycle.md"
x-soulsteads-phase: "16-admin-lifecycle"
x-soulsteads-order: 82
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["ADMIN-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ADMIN-04: Audit export

Source: [journeys/16-admin-lifecycle.md](../journeys/16-admin-lifecycle.md)

Depends on: [ADMIN-03](ADMIN-03.md)

**User job:** Answer who approved what

### Steps

1. Export audit for approval/job
2. Inspect actor/destination/time/result
3. Share redacted copy

### Pass criteria

- Export complete and redacted

### Fail criteria

- Audit trapped in UI or leaks secrets

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
