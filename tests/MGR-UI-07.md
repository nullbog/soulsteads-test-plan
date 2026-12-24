---
type: "Soulsteads Test Case"
title: "MGR-UI-07: Containers view"
description: "Executable Soulsteads test case MGR-UI-07."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-07"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 131
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-06"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-07: Containers view

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-06](MGR-UI-06.md)

**User job:** Observe/control enrolled containers

### Steps

1. Open Containers empty/enrolled
2. Inspect/control with permission
3. Deny unsafe action

### Pass criteria

- Control boundary explicit
- Confirmation exact

### Fail criteria

- Observation implied control

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
