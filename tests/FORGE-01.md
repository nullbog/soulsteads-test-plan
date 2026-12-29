---
type: "Soulsteads Test Case"
title: "FORGE-01: First workflow run"
description: "Executable Soulsteads test case FORGE-01."
tags: ["soulsteads", "test-case", "06-scheduled-readiness", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "FORGE-01"
x-soulsteads-source: "journeys/06-scheduled-readiness.md"
x-soulsteads-phase: "06-scheduled-readiness"
x-soulsteads-order: 24
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Forge"]
x-soulsteads-role: "Forge operator running the first workflow on a disposable database"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# FORGE-01: First workflow run

Source: [journeys/06-scheduled-readiness.md](../journeys/06-scheduled-readiness.md)

**User job:** Run release-readiness workflow.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Forge

**Role:** Forge operator running the first workflow on a disposable database

**Severity:** P0

### Preconditions / fixtures

- Actual Forge release/source with dedicated empty test PostgreSQL and documented no-model release-readiness echo/checklist fixture. No live GitHub or other provider.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Initialize Forge/PostgreSQL.
2. Sign in.
3. Inspect empty Overview.
4. Import release-readiness with dry-run.
5. Open Workflows and run workflow.
6. Inspect run detail.

### Expected results

1. The disposable Forge instance initializes with the intended PostgreSQL database and produces a live setup outcome.
2. The owner or operator reaches the signed-in Forge workspace.
3. The empty Overview guides the operator toward creating or importing the first workflow.
4. Dry-run validation identifies release-readiness and its proposed workflow definition, with the import or commit step clearly distinguished.
5. After the documented import completes, Workflows exposes the selected definition and starts a run with a stable ID.
6. Run detail shows that ID, its steps, captured output and evidence, and the observed terminal status.

### Negative / recovery cases

- Preview/dry-run bundle, cancel invalid harmless parameter and verify no unexpected run; correct and re-run supported fixture, compare exact final report.

### Pass criteria

- Empty state leads to import/create first workflow.
- Workflow table has explicit Open/Run.
- Run detail shows steps, output, evidence, terminal status.

### Fail criteria

- Create schedule appears before workflow exists as primary path.
- Run hidden behind workflow name only.
- Operations raw JSON is the obvious path.

### Blocked criteria

- Dedicated PostgreSQL, supported runtime or example bundle unavailable. Metadata collector separate from binary verification.

### Evidence

- Exact build/database lane, empty Overview, workflow definition and actual run ID, steps/output and terminal report digest.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop only disposable Forge/database after preserving run and receipts; no real release actions.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
