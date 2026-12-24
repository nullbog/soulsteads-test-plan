---
type: "Soulsteads Test Case"
title: "MGR-UI-03: Overview empty and populated"
description: "Executable Soulsteads test case MGR-UI-03."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-03"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 127
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-02"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-03: Overview empty and populated

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-02](MGR-UI-02.md)

**User job:** Understand fleet state

### Steps

1. Fresh local-only Overview
2. Populated suite Overview
3. Filter/search/clear

### Pass criteria

- First-team-tool CTA when empty
- Metrics/findings explain fix

### Fail criteria

- Filters dominate or false green

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
