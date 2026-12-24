---
type: "Soulsteads Test Case"
title: "MGR-04: Native app handoff"
description: "Executable Soulsteads test case MGR-04."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-04"
x-soulsteads-source: "journeys/08-operate-the-suite.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 34
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-04: Native app handoff

Source: [journeys/08-operate-the-suite.md](../journeys/08-operate-the-suite.md)

Depends on: [MGR-03](MGR-03.md)

**User job:** Open team tools from Manager.

### Steps

1. Open Workboard, Messaging, Forge, Gateway, Skillstore, Router.
2. Record sign-in, identity, project context.
3. Return to Manager.

### Pass criteria

- Link target correct; sign-in expectation stated before click.
- Identity/project context preserved where integration exists.

### Fail criteria

- Click starts second sign-in with no hint.
- App link opens wrong resource/origin.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
