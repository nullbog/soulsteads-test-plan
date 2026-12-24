---
type: "Soulsteads Test Case"
title: "MGR-UI-06: Storage view"
description: "Executable Soulsteads test case MGR-UI-06."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-06"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 130
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-05"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-06: Storage view

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-05](MGR-UI-05.md)

**User job:** Inspect storage safely

### Steps

1. Open Storage empty/populated
2. Filter/search
3. Follow finding

### Pass criteria

- Plain-language capacity/path state

### Fail criteria

- Raw paths without action

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
