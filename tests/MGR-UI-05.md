---
type: "Soulsteads Test Case"
title: "MGR-UI-05: Machines reporting"
description: "Executable Soulsteads test case MGR-UI-05."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-05"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 129
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-04"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-05: Machines reporting

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-04](MGR-UI-04.md)

**User job:** Know machine reachability

### Steps

1. Local/SSH/offline/stale machines
2. Refresh/repair
3. Add machine entry

### Pass criteria

- Reporting/stale/offline distinct
- Fix path clear

### Fail criteria

- Unavailable unexplained

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
