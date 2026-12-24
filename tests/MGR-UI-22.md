---
type: "Soulsteads Test Case"
title: "MGR-UI-22: Keyboard and screen reader"
description: "Executable Soulsteads test case MGR-UI-22."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-22"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 146
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-21"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-22: Keyboard and screen reader

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-21](MGR-UI-21.md)

**User job:** Operate without mouse/vision

### Steps

1. Keyboard nav/dialogs/forms
2. Screen reader labels/status
3. Focus after rerender

### Pass criteria

- Contextual names
- Visible focus
- Status announced once

### Fail criteria

- Duplicate Inspect/Configure/Save

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
