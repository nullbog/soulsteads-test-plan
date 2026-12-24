---
type: "Soulsteads Test Case"
title: "BOARD-04: Evidence validation trap"
description: "Executable Soulsteads test case BOARD-04."
tags: ["soulsteads", "test-case", "04-shared-team-job", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "BOARD-04"
x-soulsteads-source: "journeys/04-shared-team-job.md"
x-soulsteads-phase: "04-shared-team-job"
x-soulsteads-order: 19
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["BOARD-03"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# BOARD-04: Evidence validation trap

Source: [journeys/04-shared-team-job.md](../journeys/04-shared-team-job.md)

Depends on: [BOARD-03](BOARD-03.md)

**User job:** Submit evidence without losing work.

### Steps

1. Fill summary, evidence reference, evidence summary.
2. Click Add evidence reference.
3. Submit with extra row empty.

### Pass criteria

- Untouched extra row ignored or validation focuses it.
- Filled evidence preserved.

### Fail criteria

- Submit appears to do nothing.
- Issue stays In progress with no inline error.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
