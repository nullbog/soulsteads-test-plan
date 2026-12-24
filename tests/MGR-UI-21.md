---
type: "Soulsteads Test Case"
title: "MGR-UI-21: Mobile Manager"
description: "Executable Soulsteads test case MGR-UI-21."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-21"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 145
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-20"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-21: Mobile Manager

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-20](MGR-UI-20.md)

**User job:** Decide/repair from phone

### Steps

1. 390x844 Overview/Agents/Applications/Setup/Vault
2. Open menu/filters/dialogs

### Pass criteria

- No horizontal overflow
- Primary action reachable

### Fail criteria

- Menu pushes action away

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
