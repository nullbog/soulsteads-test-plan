---
type: "Soulsteads Test Case"
title: "PRODUCT-WORKBOARD-BOARD-05: Board scale and mobile"
description: "Executable Soulsteads test case PRODUCT-WORKBOARD-BOARD-05."
tags: ["soulsteads", "test-case", "workboard", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WORKBOARD-BOARD-05"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 214
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-WORKBOARD-BOARD-04"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WORKBOARD-BOARD-05: Board scale and mobile

Source: [products/workboard.md](../products/workboard.md)

Depends on: [PRODUCT-WORKBOARD-BOARD-04](PRODUCT-WORKBOARD-BOARD-04.md)

**Related journey:** [BOARD-05](../tests/BOARD-05.md) (same user capability, independently scoped product check).

**User job:** Scan many issues and act from phone.

### Steps

1. Create issues in every status.
2. Filter by agent/type/sprint/open.
3. Jump to Done/In review.
4. Open issue detail on mobile.
5. Check last-synced time.

### Pass criteria

- Jump control visible desktop/mobile.
- Scroll affordance clear; document does not overflow.
- Time is local with timezone or relative age.

### Fail criteria

- Columns cut off with no affordance.
- UTC time makes fresh data look stale.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
