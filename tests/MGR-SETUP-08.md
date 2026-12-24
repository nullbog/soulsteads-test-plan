---
type: "Soulsteads Test Case"
title: "MGR-SETUP-08: Set up skills/workflows/models"
description: "Executable Soulsteads test case MGR-SETUP-08."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-08"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 120
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-SETUP-07"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-08: Set up skills/workflows/models

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-07](MGR-SETUP-07.md)

**User job:** Configure Skillstore/Forge/Router

### Steps

1. Install/configure each
2. Run sample skill/workflow/alias checks

### Pass criteria

- Smoke verification per product

### Fail criteria

- Port-only readiness

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
