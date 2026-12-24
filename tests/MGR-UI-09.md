---
type: "Soulsteads Test Case"
title: "MGR-UI-09: Applications handoff"
description: "Executable Soulsteads test case MGR-UI-09."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-09"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 133
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-08"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-09: Applications handoff

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-08](MGR-UI-08.md)

**User job:** Open native apps confidently

### Steps

1. Open Workboard/Messaging/Forge/Gateway/Skillstore/Router
2. Expired native sign-in
3. Embedded/new-tab behavior

### Pass criteria

- Native sign-in warning
- Origin/loading/failure clear

### Fail criteria

- Green app masks path finding

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
