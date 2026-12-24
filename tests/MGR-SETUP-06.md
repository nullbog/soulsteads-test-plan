---
type: "Soulsteads Test Case"
title: "MGR-SETUP-06: Connect team board"
description: "Executable Soulsteads test case MGR-SETUP-06."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-06"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 118
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-SETUP-05"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-06: Connect team board

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-05](MGR-SETUP-05.md)

**User job:** Set up Workboard identities/job

### Steps

1. Install/register Workboard
2. Create project/worker/reviewer/keys
3. Complete sample issue

### Pass criteria

- Guided identity/key issuance
- Evidence review Done

### Fail criteria

- CLI-only agent onboarding

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
