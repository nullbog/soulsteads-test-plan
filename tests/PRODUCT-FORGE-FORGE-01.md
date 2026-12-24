---
type: "Soulsteads Test Case"
title: "PRODUCT-FORGE-FORGE-01: First workflow run"
description: "Executable Soulsteads test case PRODUCT-FORGE-FORGE-01."
tags: ["soulsteads", "test-case", "forge", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-FORGE-FORGE-01"
x-soulsteads-source: "products/forge.md"
x-soulsteads-phase: "forge"
x-soulsteads-order: 186
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-FORGE-FORGE-01: First workflow run

Source: [products/forge.md](../products/forge.md)

**Related journey:** [FORGE-01](../tests/FORGE-01.md) (same user capability, independently scoped product check).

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
