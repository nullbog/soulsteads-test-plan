---
type: "Soulsteads Test Case"
title: "MGR-UI-16: Setup tasks"
description: "Executable Soulsteads test case MGR-UI-16."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-16"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 140
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-15"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-16: Setup tasks

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-15](MGR-UI-15.md)

**User job:** Generate valid setup

### Steps

1. Register machine/component/app
2. Try unsupported kinds/path/port/URL
3. Preview/validate/apply

### Pass criteria

- Only valid kinds
- URL normalization
- Diff/validation

### Fail criteria

- Invalid policy generation

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
