---
type: "Soulsteads Test Case"
title: "MGR-SETUP-01: Job-first wizard"
description: "Executable Soulsteads test case MGR-SETUP-01."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-01"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 113
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-01: Job-first wizard

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

**User job:** Choose outcome before products

### Steps

1. Sign in fresh Manager
2. Pick chat/board/PR/release/scoped/skill/scheduled/fleet job
3. Review checklist/prereqs/time

### Pass criteria

- Smallest stack recommended
- Limits before install

### Fail criteria

- Empty inventory or product list only

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
