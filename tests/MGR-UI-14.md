---
type: "Soulsteads Test Case"
title: "MGR-UI-14: Activity scope"
description: "Executable Soulsteads test case MGR-UI-14."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-14"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 138
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-13"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-14: Activity scope

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-13](MGR-UI-13.md)

**User job:** Audit Manager actions

### Steps

1. Filter outcomes
2. Inspect operation detail
3. Export/redact if supported

### Pass criteria

- Manager-only vs suite-wide labeled
- Outcome terms explained

### Fail criteria

- Jargon audit

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
