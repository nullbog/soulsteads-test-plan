---
type: "Soulsteads Test Case"
title: "MGR-SETUP-03: Install from Software"
description: "Executable Soulsteads test case MGR-SETUP-03."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-03"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 115
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-SETUP-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-03: Install from Software

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-02](MGR-SETUP-02.md)

**User job:** Install needed products easily

### Steps

1. Install Messaging/Workboard/Forge/Gateway/Skillstore/Router from Manager
2. Check staged/configured/running/verified states

### Pass criteria

- Pinned/checksummed
- State labels distinct

### Fail criteria

- Binary staged claimed ready

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
