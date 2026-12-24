---
type: "Soulsteads Test Case"
title: "PRODUCT-WEBSITE-WEB-03: Mobile discovery"
description: "Executable Soulsteads test case PRODUCT-WEBSITE-WEB-03."
tags: ["soulsteads", "test-case", "discovery", "static"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WEBSITE-WEB-03"
x-soulsteads-source: "products/website.md"
x-soulsteads-phase: "discovery"
x-soulsteads-order: 209
x-soulsteads-automation-class: "static"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-WEBSITE-WEB-02"]
x-soulsteads-evidence: ["url", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WEBSITE-WEB-03: Mobile discovery

Source: [products/website.md](../products/website.md)

Depends on: [PRODUCT-WEBSITE-WEB-02](PRODUCT-WEBSITE-WEB-02.md)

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
