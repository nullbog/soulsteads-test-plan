---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-08: Register Workboard"
description: "Executable Soulsteads test case MGR-ONBOARD-08."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-08"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 108
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-07"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-08: Register Workboard

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-07](MGR-ONBOARD-07.md)

**User job:** Connect first shared board

### Steps

1. Use Setup existing local machine
2. Generate/apply/validate Workboard policy
3. Restart/refresh and open app

### Pass criteria

- Valid policy
- Native sign-in expectation clear

### Fail criteria

- Invalid TOML or unexplained second sign-in

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
