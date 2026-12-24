---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-07: Empty console first action"
description: "Executable Soulsteads test case MGR-ONBOARD-07."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-07"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 107
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-06"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-07: Empty console first action

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-06](MGR-ONBOARD-06.md)

**User job:** Add first team tool from empty state

### Steps

1. Sign in fresh
2. Inspect Overview/Machines/Agents
3. Follow primary CTA

### Pass criteria

- Local/console expected
- Register Workboard/Software/Add machine prefilled

### Fail criteria

- Empty inventory/filters only

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
