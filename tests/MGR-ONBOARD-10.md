---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-10: Software and Vault setup"
description: "Executable Soulsteads test case MGR-ONBOARD-10."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-10"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 110
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-09"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-10: Software and Vault setup

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-09](MGR-ONBOARD-09.md)

**User job:** Install/browse software and store credentials safely

### Steps

1. Open Software with one machine
2. Check/install staged package where supported
3. Create/unlock/lock Vault

### Pass criteria

- Prereqs/default machine clear
- Passphrase confirm/loss warning

### Fail criteria

- Disabled checks unexplained or vault trap

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
