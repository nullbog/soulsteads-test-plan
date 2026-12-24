---
type: "Soulsteads Test Case"
title: "MGR-SETUP-12: Upgrade backup remove"
description: "Executable Soulsteads test case MGR-SETUP-12."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-12"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 124
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-SETUP-11"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-12: Upgrade backup remove

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-11](MGR-SETUP-11.md)

**User job:** Maintain suite safely

### Steps

1. Backup
2. Upgrade one product
3. Verify recipe
4. Rollback/remove preserving state

### Pass criteria

- Version/state preserved
- Audit recorded

### Fail criteria

- Data/key loss risk

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
