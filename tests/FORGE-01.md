---
type: "Soulsteads Test Case"
title: "FORGE-01: First workflow run"
description: "Executable Soulsteads test case FORGE-01."
tags: ["soulsteads", "test-case", "06-scheduled-readiness", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "FORGE-01"
x-soulsteads-source: "journeys/06-scheduled-readiness.md"
x-soulsteads-phase: "06-scheduled-readiness"
x-soulsteads-order: 24
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# FORGE-01: First workflow run

Source: [journeys/06-scheduled-readiness.md](../journeys/06-scheduled-readiness.md)

**User job:** Run release-readiness workflow.

### Steps

1. Initialize Forge/PostgreSQL.
2. Sign in.
3. Inspect empty Overview.
4. Import release-readiness with dry-run.
5. Open Workflows and run workflow.
6. Inspect run detail.

### Pass criteria

- Empty state leads to import/create first workflow.
- Workflow table has explicit Open/Run.
- Run detail shows steps, output, evidence, terminal status.

### Fail criteria

- Create schedule appears before workflow exists as primary path.
- Run hidden behind workflow name only.
- Operations raw JSON is the obvious path.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
