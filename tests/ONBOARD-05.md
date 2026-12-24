---
type: "Soulsteads Test Case"
title: "ONBOARD-05: Ask your agent to set it up"
description: "Executable Soulsteads test case ONBOARD-05."
tags: ["soulsteads", "test-case", "17-install-and-onboarding", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ONBOARD-05"
x-soulsteads-source: "journeys/17-install-and-onboarding.md"
x-soulsteads-phase: "17-install-and-onboarding"
x-soulsteads-order: 87
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["ONBOARD-04"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ONBOARD-05: Ask your agent to set it up

Source: [journeys/17-install-and-onboarding.md](../journeys/17-install-and-onboarding.md)

Depends on: [ONBOARD-04](ONBOARD-04.md)

**User job:** Use agent-assisted setup safely

### Steps

1. Give setup prompt to coding agent
2. Review commands/secrets
3. Verify result

### Pass criteria

- Prompt prominent, secrets not pasted, verification clear

### Fail criteria

- Prompt buried or unsafe

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
