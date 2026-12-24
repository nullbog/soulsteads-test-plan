---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-03: Preflight fit"
description: "Executable Soulsteads test case MGR-ONBOARD-03."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-03"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 103
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-03: Preflight fit

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-02](MGR-ONBOARD-02.md)

**User job:** Fail early with fix

### Steps

1. Test root/sudo, no systemd, macOS SSH-only, unsupported glibc/arch, busy port
2. Record installer output

### Pass criteria

- Nothing/partial state explicit
- Fix/foreground alternative given

### Fail criteria

- Generic failure or partial ambiguity

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
