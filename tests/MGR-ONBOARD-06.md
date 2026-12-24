---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-06: Legacy access-key sign-in"
description: "Executable Soulsteads test case MGR-ONBOARD-06."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-06"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 106
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-05"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-06: Legacy access-key sign-in

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-05](MGR-ONBOARD-05.md)

**User job:** Sign in to older install

### Steps

1. Open access-key install
2. Find key help
3. Wrong key then correct key
4. Opt into owner account if offered

### Pass criteria

- Key location/recovery clear
- Session behavior clear

### Fail criteria

- Wrong-key dead end

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
