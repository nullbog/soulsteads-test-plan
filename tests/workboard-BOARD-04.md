---
type: "Soulsteads Test Case"
title: "BOARD-04: Evidence validation trap"
description: "Executable Soulsteads test case BOARD-04."
tags: ["soulsteads", "test-case", "workboard", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "BOARD-04"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 213
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["BOARD-03"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# BOARD-04: Evidence validation trap

Source: [products/workboard.md](../products/workboard.md)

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
