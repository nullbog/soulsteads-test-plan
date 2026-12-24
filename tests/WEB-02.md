---
type: "Soulsteads Test Case"
title: "WEB-02: Choose by task"
description: "Executable Soulsteads test case WEB-02."
tags: ["soulsteads", "test-case", "discovery", "static"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "WEB-02"
x-soulsteads-source: "journeys/01-discovery-and-first-entry.md"
x-soulsteads-phase: "discovery"
x-soulsteads-order: 2
x-soulsteads-automation-class: "static"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["WEB-01"]
x-soulsteads-evidence: ["url", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# WEB-02: Choose by task

Source: [journeys/01-discovery-and-first-entry.md](../journeys/01-discovery-and-first-entry.md)

Depends on: [WEB-01](WEB-01.md)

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
