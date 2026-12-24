---
type: "Soulsteads Test Case"
title: "PRODUCT-WORKBOARD-BOARD-02: Create actionable issue"
description: "Executable Soulsteads test case PRODUCT-WORKBOARD-BOARD-02."
tags: ["soulsteads", "test-case", "workboard", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WORKBOARD-BOARD-02"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 211
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-WORKBOARD-BOARD-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WORKBOARD-BOARD-02: Create actionable issue

Source: [products/workboard.md](../products/workboard.md)

Depends on: [PRODUCT-WORKBOARD-BOARD-01](PRODUCT-WORKBOARD-BOARD-01.md)

**Related journey:** [BOARD-02](../tests/BOARD-02.md) (same user capability, independently scoped product check).

**User job:** Give worker enough context to succeed.

### Steps

1. Create issue with title, description, acceptance criteria, assignee,
   sprint, priority, labels, estimate, parent.
2. Save and reopen.
3. Check card and detail.

### Pass criteria

- Core fields visible without opening More details.
- Criteria/assignee/sprint persist.
- Next actor clear.

### Fail criteria

- Acceptance criteria/assignee/sprint buried.
- Issue starts in unexpected state without explanation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
