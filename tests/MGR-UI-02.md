---
type: "Soulsteads Test Case"
title: "MGR-UI-02: Navigation and attention badges"
description: "Executable Soulsteads test case MGR-UI-02."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-02"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 126
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-01"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-02: Navigation and attention badges

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-01](MGR-UI-01.md)

**User job:** Find next action

### Steps

1. Count nav destinations
2. Create findings/approvals/failures
3. Find attention from Overview/mobile

### Pass criteria

- Grouped nav with badges
- Primary action visible

### Fail criteria

- Fourteen destinations no priority

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
