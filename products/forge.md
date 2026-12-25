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

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

### Preconditions / fixtures

- Actual Forge release/source with dedicated empty test PostgreSQL and documented no-model release-readiness echo/checklist fixture. No live GitHub or other provider. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Initialize Forge/PostgreSQL.
2. Sign in.
3. Inspect empty Overview.
4. Import release-readiness with dry-run.
5. Open Workflows and run workflow.
6. Inspect run detail.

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

## PRODUCT-FORGE-FORGE-02: Schedule lifecycle

**Related journey:** [FORGE-02](../tests/FORGE-02.md) (same user capability, independently scoped product check).

**User job:** Automate recurring readiness.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

### Preconditions / fixtures

- Actual Forge fixture workflow with harmless output and dedicated PostgreSQL; documented scheduler and America/Chicago plus UTC display, test-only schedule. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create hourly schedule in America/Chicago.
2. Check timing.
3. Pause, resume, run once, edit, delete.
4. Reload/sign in again.

### Negative / recovery cases

- Pause and verify no further expected fixture work until resumed; cancel deletion once then perform only approved fixture removal, verify history remains and no duplicate occurrence.

### Pass criteria

- Next due local time and timezone clear.
- Paused/deleted states explicit; history retained.
- Session reload behavior explained.

### Fail criteria

- Header UTC conflicts with local detail without label.
- Delete confirmation/result unclear.

### Blocked criteria

- Supported schedule runner, controlled clock or real observation window unavailable; schedule created does not establish executed run.

### Evidence

- Schedule ID, timestamps/timezone, next due, actual occurrence and linked run outcome, pause/resume/delete receipt and retained history.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Pause/remove only disposable schedule and stop test service after review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-FORGE-FORGE-03: Operator surfaces

**Related journey:** [FORGE-03](../tests/FORGE-03.md) (same user capability, independently scoped product check).

**User job:** Configure providers/runners/plugins/settings safely.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual Forge using dedicated disposable PostgreSQL and no external model; exact release/source, fixture runner/provider or documented no-model examples. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Sign in and navigate Agents, Queues, Approvals, Operations, Skills, Providers, Settings, Transfer and Plugins only where present; record absent/disabled surfaces
2. Inspect empty and populated operator views; identify advanced controls versus ordinary workflow task guidance
3. Find supported provider/runner/plugin configuration via visible navigation; check labels, examples and validation before save
4. Enter harmless invalid fixture input, observe meaningful field guidance; cancel and compare original config
5. If supported and explicitly authorized, save a benign local fixture config and verify receipt/selected status; use test run to verify resulting behavior
6. Return to workflow view and confirm settings mutation is not represented as completed workflow
7. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Advanced surfaces labeled and grouped/searchable as supported
- Field validation/error/allowed prerequisites understandable, cancel preserves config
- Actual configured status and real test workflow result distinguished
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- Long undifferentiated settings list, duplicate action labels or opaque raw field
- Unsupported plugin install falsely offered; save mutates unselected fixture or exposes credentials
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- View/navigation matrix, blank/invalid form, cancel and approved local receipt, real workflow result. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
