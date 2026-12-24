---
type: "Soulsteads Test Case"
title: "ONBOARD-03: Canonical install path"
description: "Executable Soulsteads test case ONBOARD-03."
tags: ["soulsteads", "test-case", "17-install-and-onboarding", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ONBOARD-03"
x-soulsteads-source: "journeys/17-install-and-onboarding.md"
x-soulsteads-phase: "17-install-and-onboarding"
x-soulsteads-order: 85
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["ONBOARD-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ONBOARD-03: Canonical install path

Source: [journeys/17-install-and-onboarding.md](../journeys/17-install-and-onboarding.md)

Depends on: [ONBOARD-02](ONBOARD-02.md)

**User job:** Install without contradictory instructions

### Steps

1. Follow website/README/release path only
2. Record commands/time/errors

### Pass criteria

- One path, prebuilt first, checksum/trust clear

### Fail criteria

- Source build default or conflicting commands

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
