---
type: "Soulsteads Test Case"
title: "MGR-SETUP-04: Configure policy automatically"
description: "Executable Soulsteads test case MGR-SETUP-04."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-04"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 116
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-SETUP-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-04: Configure policy automatically

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-03](MGR-SETUP-03.md)

**User job:** Avoid hand-edit TOML/JSON

### Steps

1. Run recipe setup
2. Preview generated policy/config diff
3. Apply and validate

### Pass criteria

- Valid policy
- Undo/repair path

### Fail criteria

- Manual TOML happy path or invalid generation

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
