---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-02: Install path outcomes"
description: "Executable Soulsteads test case MGR-ONBOARD-02."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-02"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 102
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-02: Install path outcomes

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-01](MGR-ONBOARD-01.md)

**User job:** Choose service, CLI-only, Homebrew, package, or source

### Steps

1. Compare page/README/guides
2. Pick service console path
3. Verify command outcome before running

### Pass criteria

- Outcome named before command
- Checksum/trust clear

### Fail criteria

- CLI-only mistaken for service console

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
