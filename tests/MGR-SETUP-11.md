---
type: "Soulsteads Test Case"
title: "MGR-SETUP-11: Attention and operate"
description: "Executable Soulsteads test case MGR-SETUP-11."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-11"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 123
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-SETUP-10"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-11: Attention and operate

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-10](MGR-SETUP-10.md)

**User job:** Operate after setup

### Steps

1. Create approval/blocker/failure/stale service
2. Open Manager attention queue
3. Act from mobile/desktop

### Pass criteria

- Unified owner/expiry/action queue

### Fail criteria

- Decisions scattered

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
