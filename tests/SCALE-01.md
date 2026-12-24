---
type: "Soulsteads Test Case"
title: "SCALE-01: Many issues/runs/approvals"
description: "Executable Soulsteads test case SCALE-01."
tags: ["soulsteads", "test-case", "15-scale-and-concurrency", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SCALE-01"
x-soulsteads-source: "journeys/15-scale-and-concurrency.md"
x-soulsteads-phase: "15-scale-and-concurrency"
x-soulsteads-order: 76
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SCALE-01: Many issues/runs/approvals

Source: [journeys/15-scale-and-concurrency.md](../journeys/15-scale-and-concurrency.md)

**User job:** Scan real team volume

### Steps

1. Create 100+ issues/runs/approvals/resources
2. Search/filter/jump/paginate
3. Test mobile

### Pass criteria

- Primary action findable
- Counts/filters accurate

### Fail criteria

- Overflow or indistinguishable rows

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
