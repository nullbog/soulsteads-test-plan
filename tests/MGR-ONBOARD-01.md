---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-01: Manager page decision"
description: "Executable Soulsteads test case MGR-ONBOARD-01."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-01"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 101
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-01: Manager page decision

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

**User job:** Decide if Manager is right first install

### Steps

1. Open Soulsteads page and Manager repo page
2. Read hero/card/quickstart
3. State outcome, limits, platform, service need

### Pass criteria

- Manager purpose/limits/version/platform clear
- Primary install path obvious

### Fail criteria

- Manager implied automatic discovery or interchangeable install paths

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
