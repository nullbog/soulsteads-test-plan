---
type: "Soulsteads Test Case"
title: "MGR-UI-19: Dialogs confirmations"
description: "Executable Soulsteads test case MGR-UI-19."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-19"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 143
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-18"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-19: Dialogs confirmations

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-18](MGR-UI-18.md)

**User job:** Avoid destructive mistakes

### Steps

1. Restart service, disable plugin, apply policy, delete/revoke
2. Cancel and confirm

### Pass criteria

- Exact consequence
- Cancel visible no-op
- Focus return

### Fail criteria

- Native/vague confirmation

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
