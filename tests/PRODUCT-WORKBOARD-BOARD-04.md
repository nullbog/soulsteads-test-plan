---
type: "Soulsteads Test Case"
title: "PRODUCT-WORKBOARD-BOARD-04: Evidence validation trap"
description: "Executable Soulsteads test case PRODUCT-WORKBOARD-BOARD-04."
tags: ["soulsteads", "test-case", "workboard", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WORKBOARD-BOARD-04"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 213
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-WORKBOARD-BOARD-03"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WORKBOARD-BOARD-04: Evidence validation trap

Source: [products/workboard.md](../products/workboard.md)

Depends on: [PRODUCT-WORKBOARD-BOARD-03](PRODUCT-WORKBOARD-BOARD-03.md)

**Related journey:** [BOARD-04](../tests/BOARD-04.md) (same user capability, independently scoped product check).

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
