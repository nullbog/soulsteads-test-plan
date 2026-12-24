---
type: "Soulsteads Test Case"
title: "MGR-UI-04: Agents logical grouping"
description: "Executable Soulsteads test case MGR-UI-04."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-04"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 128
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-03"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-04: Agents logical grouping

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-03](MGR-UI-03.md)

**User job:** See agent dependencies

### Steps

1. Open worker/reviewer/team agents
2. Inspect resources across machines
3. Check shared gateway impact

### Pass criteria

- Logical agent vs native identity clear
- Dependencies grouped

### Fail criteria

- Path findings disappear or identity guessed

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
