---
type: "Soulsteads Test Case"
title: "MGR-03: Health truth"
description: "Executable Soulsteads test case MGR-03."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-03"
x-soulsteads-source: "journeys/08-operate-the-suite.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 33
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-03: Health truth

Source: [journeys/08-operate-the-suite.md](../journeys/08-operate-the-suite.md)

Depends on: [MGR-02](MGR-02.md)

**User job:** Know what is reachable, observed, controlled, needs setup.

### Steps

1. Register Workboard, Messaging, Forge, Gateway, Skillstore, Router,
   Homes, Harness.
2. Stop one service, break one path, misconfigure one app URL.
3. Compare Overview, Agents, Machines, Services, Applications.
4. Follow finding fix links.

### Pass criteria

- Health consistent across pages.
- Finding explains missing/unreadable/unconfigured path.
- Services distinguishes reachable from systemd-controlled.

### Fail criteria

- Overview Need attention while Applications green with no explanation.
- Path unavailable with TCP open and no reason/fix.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
