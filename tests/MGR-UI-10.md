---
type: "Soulsteads Test Case"
title: "MGR-UI-10: Software catalog/install"
description: "Executable Soulsteads test case MGR-UI-10."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-10"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 134
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-09"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-10: Software catalog/install

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-09](MGR-UI-09.md)

**User job:** Install/configure/verify products

### Steps

1. Browse Software one/multiple machines
2. Check local install
3. Stage/install/configure/start/verify

### Pass criteria

- Catalog/staged/configured/running/verified distinct
- Default machine/prereq clear

### Fail criteria

- Disabled check unexplained or staged claimed ready

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
