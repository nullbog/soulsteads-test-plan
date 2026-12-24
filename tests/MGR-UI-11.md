---
type: "Soulsteads Test Case"
title: "MGR-UI-11: MCP Registry"
description: "Executable Soulsteads test case MGR-UI-11."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-11"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 135
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-UI-10"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-11: MCP Registry

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

Depends on: [MGR-UI-10](MGR-UI-10.md)

**User job:** Enroll MCP servers

### Steps

1. Empty registry
2. Enroll Workboard/Forge/Skillstore MCP
3. Verify protocol vs port observation

### Pass criteria

- Enrollment next step
- Protocol verification labeled

### Fail criteria

- Port observation claimed MCP ready

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
