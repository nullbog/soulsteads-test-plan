---
type: "Soulsteads Test Case"
title: "MGR-UI-01: Sign-in and enrollment UI"
description: "Executable Soulsteads test case MGR-UI-01."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-01"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 125
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-01: Sign-in and enrollment UI

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Enter console safely

### Steps

1. Test owner enrollment, username/password, legacy access key, wrong credentials, expired code
2. Reload/new tab/sign-out

### Pass criteria

- Key/code help and recovery clear
- Session lifetime clear

### Fail criteria

- Vocabulary blur or wrong-key dead end

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
