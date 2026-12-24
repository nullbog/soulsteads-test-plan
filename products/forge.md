---
type: "Product Test Surface"
title: "Agent Forge"
description: "Soulsteads test plan concept: Agent Forge."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/forge.md"
---

# Agent Forge

Scheduled/on-demand workflows, runs, schedules, evidence.



## PRODUCT-FORGE-FORGE-01: First workflow run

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

## PRODUCT-FORGE-FORGE-02: Schedule lifecycle

**Related journey:** [FORGE-02](../tests/FORGE-02.md) (same user capability, independently scoped product check).

**User job:** Automate recurring readiness.

### Steps

1. Create hourly schedule in America/Chicago.
2. Check timing.
3. Pause, resume, run once, edit, delete.
4. Reload/sign in again.

### Pass criteria

- Next due local time and timezone clear.
- Paused/deleted states explicit; history retained.
- Session reload behavior explained.

### Fail criteria

- Header UTC conflicts with local detail without label.
- Delete confirmation/result unclear.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-FORGE-FORGE-03: Operator surfaces

**Related journey:** [FORGE-03](../tests/FORGE-03.md) (same user capability, independently scoped product check).

**User job:** Configure providers/runners/plugins/settings safely.

### Steps

1. Open Agents, Queues, Approvals, Operations, Skills, Providers,
   Settings, Transfer, Plugins.
2. Search/group settings.
3. Validate provider/runner/plugin before save/install.

### Pass criteria

- Advanced surfaces labeled advanced.
- Raw JSON fields have examples/validation.
- Settings grouped/searchable with plain descriptions.

### Fail criteria

- Long raw-key list with no grouping.
- Duplicate labels make actions ambiguous.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
