---
type: "Soulsteads Test Case"
title: "REL-04: Duplicate trigger/idempotency"
description: "Executable Soulsteads test case REL-04."
tags: ["soulsteads", "test-case", "14-reliability-and-recovery", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "REL-04"
x-soulsteads-source: "journeys/14-reliability-and-recovery.md"
x-soulsteads-phase: "14-reliability-and-recovery"
x-soulsteads-order: 75
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["REL-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# REL-04: Duplicate trigger/idempotency

Source: [journeys/14-reliability-and-recovery.md](../journeys/14-reliability-and-recovery.md)

Depends on: [REL-03](REL-03.md)

**User job:** Avoid duplicate jobs/actions

### Steps

1. Send duplicate Forge/Gateway/Workboard triggers
2. Inspect runs/issues/receipts

### Pass criteria

- Duplicate detected or safely idempotent

### Fail criteria

- Duplicate external action

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
