---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-11: Remote access"
description: "Executable Soulsteads test case MGR-ONBOARD-11."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-11"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 111
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-10"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-11: Remote access

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-10](MGR-ONBOARD-10.md)

**User job:** Reach console from another computer safely

### Steps

1. Use SSH tunnel/private HTTPS guidance
2. Sign in remotely
3. Verify no public exposure claim

### Pass criteria

- Loopback/tunnel model clear

### Fail criteria

- Public exposure implied

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
