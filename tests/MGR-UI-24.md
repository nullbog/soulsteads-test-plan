---
type: "Soulsteads Test Case"
title: "MGR-UI-24: Long content and many rows"
description: "Executable Soulsteads test case MGR-UI-24."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-24"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 148
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-23"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-24: Long content and many rows

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-23](MGR-UI-23.md)

**User job:** Scan real fleet data

### Steps

1. Long names/paths/URLs
2. 100+ resources
3. Tables/cards/mobile

### Pass criteria

- Copyable IDs
- Actions visible

### Fail criteria

- Overflow hides action

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
