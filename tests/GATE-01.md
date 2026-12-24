---
type: "Soulsteads Test Case"
title: "GATE-01: First scoped key"
description: "Executable Soulsteads test case GATE-01."
tags: ["soulsteads", "test-case", "07-sensitive-external-action", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "GATE-01"
x-soulsteads-source: "journeys/07-sensitive-external-action.md"
x-soulsteads-phase: "07-sensitive-external-action"
x-soulsteads-order: 28
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# GATE-01: First scoped key

Source: [journeys/07-sensitive-external-action.md](../journeys/07-sensitive-external-action.md)

**User job:** Let worker check external service without provider key.

### Steps

1. Start Gateway with missing bootstrap key.
2. Create bootstrap key and owner account.
3. Inspect policy dashboard.
4. Issue worker key for automatic and approval routes.

### Pass criteria

- Missing bootstrap error names file/env.
- Dashboard shows workloads, operations, destinations, coverage.
- Key shown once, lifetime/revoke clear.

### Fail criteria

- Bare OS error.
- Default workload hides approval assignment without cue.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
