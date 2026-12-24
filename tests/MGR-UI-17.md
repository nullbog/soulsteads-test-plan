---
type: "Soulsteads Test Case"
title: "MGR-UI-17: Health consistency"
description: "Executable Soulsteads test case MGR-UI-17."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-17"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 141
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-16"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-17: Health consistency

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-16](MGR-UI-16.md)

**User job:** Trust status across pages

### Steps

1. Break path/port/service/app
2. Compare Overview/Agents/Services/Applications
3. Repair

### Pass criteria

- Same truth everywhere
- Cause/fix named

### Fail criteria

- Overview red Applications green unexplained

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
