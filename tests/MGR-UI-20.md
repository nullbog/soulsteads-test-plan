---
type: "Soulsteads Test Case"
title: "MGR-UI-20: Loading stale disconnected"
description: "Executable Soulsteads test case MGR-UI-20."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-20"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 144
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-19"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-20: Loading stale disconnected

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-19](MGR-UI-19.md)

**User job:** Know freshness

### Steps

1. Throttle/stop Manager APIs
2. Refresh
3. Restore

### Pass criteria

- Loading/stale/disconnected distinct

### Fail criteria

- Stale looks fresh

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
