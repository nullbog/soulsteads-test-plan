---
type: "Soulsteads Test Case"
title: "REL-03: Claim lease expiry"
description: "Executable Soulsteads test case REL-03."
tags: ["soulsteads", "test-case", "14-reliability-and-recovery", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "REL-03"
x-soulsteads-source: "journeys/14-reliability-and-recovery.md"
x-soulsteads-phase: "14-reliability-and-recovery"
x-soulsteads-order: 74
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["REL-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# REL-03: Claim lease expiry

Source: [journeys/14-reliability-and-recovery.md](../journeys/14-reliability-and-recovery.md)

Depends on: [REL-02](REL-02.md)

**User job:** Recover abandoned work

### Steps

1. Claim issue
2. Let lease expire or kill worker
3. Reassign/reclaim

### Pass criteria

- Lease state visible
- Safe reclaim path

### Fail criteria

- Work stuck with no owner

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
