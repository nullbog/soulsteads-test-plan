---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-05: Owner enrollment"
description: "Executable Soulsteads test case MGR-ONBOARD-05."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-05"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 105
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-04"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-05: Owner enrollment

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-04](MGR-ONBOARD-04.md)

**User job:** Create owner login safely

### Steps

1. Issue enrollment code
2. Create username/password
3. Test expired/wrong code and sign-in

### Pass criteria

- Expiry/reissue/password-save/session clear

### Fail criteria

- Code/key/vault vocabulary blurred

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
