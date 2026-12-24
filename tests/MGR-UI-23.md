---
type: "Soulsteads Test Case"
title: "MGR-UI-23: Theme contrast motion"
description: "Executable Soulsteads test case MGR-UI-23."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-23"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 147
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-22"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-23: Theme contrast motion

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-22](MGR-UI-22.md)

**User job:** Use in dark/light/forced colors

### Steps

1. Toggle theme/OS modes
2. Check chips/focus/disabled/charts

### Pass criteria

- Contrast passes
- Status not color-only

### Fail criteria

- Focus/status disappears

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
