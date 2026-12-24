---
type: "Soulsteads Test Case"
title: "ONBOARD-02: Platform fit before install"
description: "Executable Soulsteads test case ONBOARD-02."
tags: ["soulsteads", "test-case", "17-install-and-onboarding", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ONBOARD-02"
x-soulsteads-source: "journeys/17-install-and-onboarding.md"
x-soulsteads-phase: "17-install-and-onboarding"
x-soulsteads-order: 84
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["ONBOARD-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ONBOARD-02: Platform fit before install

Source: [journeys/17-install-and-onboarding.md](../journeys/17-install-and-onboarding.md)

Depends on: [ONBOARD-01](ONBOARD-01.md)

**User job:** Avoid late exclusion

### Steps

1. Check Linux/macOS/Windows/ARM/glibc/systemd/Postgres/Podman/model needs
2. Start install

### Pass criteria

- Limits/prereqs shown before command

### Fail criteria

- Failure discovered mid-install

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
