---
type: "Product Test Surface"
title: "Website"
description: "Soulsteads test plan concept: Website."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/website.md"
---

# Website

Discovery and catalog truth.



## PRODUCT-WEBSITE-WEB-01: Five-second category test

**Related journey:** [WEB-01](../tests/WEB-01.md) (same user capability, independently scoped product check).

**User job:** A team lead decides whether Soulsteads fits their problem.

### Steps

1. Open production website.
2. Read hero only for five seconds.
3. Say what Soulsteads is, who it is for, and first click.

### Pass criteria

- Answer includes team/shared agent work, not only personal assistant.
- First click leads to Messaging, Workboard, or another runnable wedge.

### Fail criteria

- User thinks it is only a chatbot, model host, or machine monitor.
- Hero leads to architecture before a job.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WEBSITE-WEB-02: Choose by task

**Related journey:** [WEB-02](../tests/WEB-02.md) (same user capability, independently scoped product check).

**User job:** Find the right tool for chat, shared work, approvals, skills,

### Steps

1. Use every task filter.
2. Open each product card.
3. Compare card claim with README/release/live UI.

### Pass criteria

- Counts change; no no-op filter.
- Each card names surface, maturity, install path, first result.
- Workboard is not undersold as read-only if editable.

### Fail criteria

- Filter counts identical without explanation.
- Website claims contradict live behavior.
- Screenshot/demo absent where decision is made.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WEBSITE-WEB-03: Mobile discovery

**Related journey:** [WEB-03](../tests/WEB-03.md) (same user capability, independently scoped product check).

**User job:** Evaluate Soulsteads from phone.

### Steps

1. Open website at 390x844.
2. Open/close menu.
3. Reach install/quickstart for Messaging and Workboard.

### Pass criteria

- No horizontal overflow.
- Primary actions reachable without excessive scroll.

### Fail criteria

- Menu traps focus, content overflows, install path buried.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
