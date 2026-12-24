---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-09: Enroll profile or machine"
description: "Executable Soulsteads test case MGR-ONBOARD-09."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-09"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 109
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-08"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-09: Enroll profile or machine

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-08](MGR-ONBOARD-08.md)

**User job:** Expand beyond local console

### Steps

1. Enroll Hermes/OpenClaw profile or SSH machine
2. Verify Agents/Machines/Services

### Pass criteria

- Observation vs control clear
- Health consistent

### Fail criteria

- False green or manual policy trap

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
