---
type: "Soulsteads Test Case"
title: "MGR-UI-18: Filters search saved scopes"
description: "Executable Soulsteads test case MGR-UI-18."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-18"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 142
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-17"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-18: Filters search saved scopes

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-17](MGR-UI-17.md)

**User job:** Find resources at scale

### Steps

1. Many resources/machines/agents
2. Search/filter/clear/save scope
3. Filtered-empty state

### Pass criteria

- Active filters visible
- Clear action

### Fail criteria

- Filter-no-match looks data loss

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
