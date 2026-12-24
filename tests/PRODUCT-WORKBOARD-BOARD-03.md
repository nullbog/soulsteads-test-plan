---
type: "Soulsteads Test Case"
title: "PRODUCT-WORKBOARD-BOARD-03: Claim, work, evidence, review, Done"
description: "Executable Soulsteads test case PRODUCT-WORKBOARD-BOARD-03."
tags: ["soulsteads", "test-case", "workboard", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WORKBOARD-BOARD-03"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 212
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-WORKBOARD-BOARD-02"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WORKBOARD-BOARD-03: Claim, work, evidence, review, Done

Source: [products/workboard.md](../products/workboard.md)

Depends on: [PRODUCT-WORKBOARD-BOARD-02](PRODUCT-WORKBOARD-BOARD-02.md)

**Related journey:** [BOARD-03](../tests/BOARD-03.md) (same user capability, independently scoped product check).

**User job:** Complete shared job with independent review.

### Steps

1. Owner moves issue to Ready.
2. Worker claims/starts.
3. Worker comments.
4. Worker submits evidence.
5. Reviewer requests changes.
6. Worker resubmits.
7. Reviewer approves.
8. Mark Done.

### Pass criteria

- Claim owner/lease expiry visible.
- Evidence and criteria shown together.
- Next actor updates at each step.
- Approved state shows primary Mark done.
- Done clears Needs attention/metrics and stale Mark done.

### Fail criteria

- No lease shown as confusing worker state.
- Approved issue still looks unfinished.
- Mark done remains after Done.
- Metrics count in-review/no-lease as agents at work.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
