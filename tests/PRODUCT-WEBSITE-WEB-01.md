---
type: "Soulsteads Test Case"
title: "PRODUCT-WEBSITE-WEB-01: Five-second category test"
description: "Executable Soulsteads test case PRODUCT-WEBSITE-WEB-01."
tags: ["soulsteads", "test-case", "discovery", "human"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WEBSITE-WEB-01"
x-soulsteads-source: "products/website.md"
x-soulsteads-phase: "discovery"
x-soulsteads-order: 207
x-soulsteads-automation-class: "human"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["url", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WEBSITE-WEB-01: Five-second category test

Source: [products/website.md](../products/website.md)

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
