---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-12: Upgrade backup uninstall"
description: "Executable Soulsteads test case MGR-ONBOARD-12."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-12"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 112
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-11"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-12: Upgrade backup uninstall

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-11](MGR-ONBOARD-11.md)

**User job:** Operate Manager lifecycle

### Steps

1. Backup state
2. Upgrade/rollback
3. Stop/disable/uninstall preserving state

### Pass criteria

- Key/state/history preserved
- Verify sign-in/inventory

### Fail criteria

- State deletion risk

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
