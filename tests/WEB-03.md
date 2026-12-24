---
type: "Soulsteads Test Case"
title: "WEB-03: Mobile discovery"
description: "Executable Soulsteads test case WEB-03."
tags: ["soulsteads", "test-case", "discovery", "static"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "WEB-03"
x-soulsteads-source: "journeys/01-discovery-and-first-entry.md"
x-soulsteads-phase: "discovery"
x-soulsteads-order: 3
x-soulsteads-automation-class: "static"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["WEB-02"]
x-soulsteads-evidence: ["url", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# WEB-03: Mobile discovery

Source: [journeys/01-discovery-and-first-entry.md](../journeys/01-discovery-and-first-entry.md)

Depends on: [WEB-02](WEB-02.md)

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
