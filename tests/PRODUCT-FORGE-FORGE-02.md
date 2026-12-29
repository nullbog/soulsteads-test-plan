---
type: "Soulsteads Test Case"
title: "PRODUCT-FORGE-FORGE-02: Schedule lifecycle"
description: "Executable Soulsteads test case PRODUCT-FORGE-FORGE-02."
tags: ["soulsteads", "test-case", "forge", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-FORGE-FORGE-02"
x-soulsteads-source: "products/forge.md"
x-soulsteads-phase: "forge"
x-soulsteads-order: 187
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-FORGE-FORGE-01"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Forge"]
x-soulsteads-role: "Workflow operator responsible for schedule timing and state"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-FORGE-FORGE-02: Schedule lifecycle

Source: [products/forge.md](../products/forge.md)

Depends on: [PRODUCT-FORGE-FORGE-01](PRODUCT-FORGE-FORGE-01.md)

**Related journey:** [FORGE-02](../tests/FORGE-02.md) (same user capability, independently scoped product check).

**User job:** Automate recurring readiness.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Forge

**Role:** Workflow operator responsible for schedule timing and state

**Severity:** P1

### Preconditions / fixtures

- Actual Forge fixture workflow with harmless output and dedicated PostgreSQL; documented scheduler and America/Chicago plus UTC display, test-only schedule. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create hourly schedule in America/Chicago.
2. Check timing.
3. Pause, resume, run once, edit, delete.
4. Reload/sign in again.

### Expected results

1. The scheduler saves a fixture entry with the hourly cadence and America/Chicago timezone.
2. The next due timestamp agrees with the hourly schedule in the named timezone.
3. Pause and resume update the scheduler state, run once records a run, edits are reflected in the saved definition, and deletion removes future firing while preserving history.
4. After reload or documented sign-in the schedule's deleted or inactive state and the recorded runs remain intelligible.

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
