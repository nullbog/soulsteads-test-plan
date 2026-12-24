---
type: "Soulsteads Test Case"
title: "MGR-UI-08: Services view"
description: "Executable Soulsteads test case MGR-UI-08."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-08"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 132
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-07"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-08: Services view

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-07](MGR-UI-07.md)

**User job:** Understand running vs enrolled services

### Steps

1. Foreground, systemd, missing, failed services
2. Restart enrolled service
3. Verify native app

### Pass criteria

- Reachable/unmanaged/enrolled distinct
- Restart consequence clear

### Fail criteria

- Zero counts imply nothing running

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
