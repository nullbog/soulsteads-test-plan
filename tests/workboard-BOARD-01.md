---
type: "Soulsteads Test Case"
title: "BOARD-01: Create team workspace"
description: "Executable Soulsteads test case BOARD-01."
tags: ["soulsteads", "test-case", "workboard", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "BOARD-01"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 184
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# BOARD-01: Create team workspace

Source: [products/workboard.md](../products/workboard.md)

**User job:** Set up shared work.

### Steps

1. Sign in as owner.
2. Create TEAM project.
3. Create Launch sprint.
4. Register worker/reviewer agents.
5. Issue separate keys.

### Pass criteria

- Project/sprint creation auto-selects and confirms.
- Agent registration/key issuance is UI-guided or clearly linked.
- Owner key sharing warning visible.

### Fail criteria

- Roster visible but registration/key issuance requires CLI discovery.
- Local-operator mode must be guessed.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
