---
type: "Soulsteads Test Case"
title: "MGR-SETUP-09: Recipe verification"
description: "Executable Soulsteads test case MGR-SETUP-09."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-09"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 121
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-SETUP-08"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-09: Recipe verification

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-08](MGR-SETUP-08.md)

**User job:** Prove whole job works

### Steps

1. Run PR reviewer/release/triage/checker recipe
2. Inspect evidence links
3. Trigger failure/escalation

### Pass criteria

- End-to-end evidence
- Failure owner clear

### Fail criteria

- Manual relay between consoles

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
