---
type: "Soulsteads Test Case"
title: "JOB-15: Backup, upgrade, restore"
description: "Executable Soulsteads test case JOB-15."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-15"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 67
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-14"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Forge", "Skillstore", "Agent Home", "Gateway", "Manager"]
x-soulsteads-role: "Backup and release operator responsible for retained fixture state"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-15: Backup, upgrade, restore

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-14](JOB-14.md)

**User job:** Upgrade without losing team state.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Forge, Skillstore, Agent Home, Gateway, Manager

**Role:** Backup and release operator responsible for retained fixture state

**Severity:** P0

### Preconditions / fixtures

- Separate isolated native fixtures for supported Workboard, Forge, Skillstore, Home, Gateway and Manager, known harmless artifact/record and exact versions, verified backups and compatible restore environments.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Record versions/state.
2. Back up Workboard, Forge, Skillstore, Home, Gateway, Manager.
3. Upgrade and rerun smoke journey.
4. Restore/rollback and verify.

### Expected results

1. The baseline records exact product versions and stable fixture objects with enough evidence to compare after recovery.
2. Each supported backup produces a readable receipt or artifact covering its declared fixture data.
3. The upgraded instances identify their new versions and reproduce each required smoke result with the baseline records present.
4. The documented restore or rollback returns to the intended version and produces matching durable fixture objects and a successful smoke result.

### Negative / recovery cases

- Upgrade a supported fixture one product at a time; if compatibility or restore is not established, record the specific blocked product rather than taking a risky action. Run restore on separate disposable state and rerun the same harmless job. Do not treat install receipts alone as restored usability.

### Pass criteria

- Backup/restore receipts and version labels clear; state survives.

### Fail criteria

- Release/main truth unclear; restore untested or silent data loss.

### Blocked criteria

- One or more supported products lack actual runtime, compatible version pair, backup/restore path, verified backup, or authority to change fixture. Remaining independent lanes can continue.

### Evidence

- Product-by-product version/digest, backup scope receipts, before/after record IDs, actual smoke job and separate restored readback, unsupported lanes.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Preserve originals and verified backups, stop temporary services, remove only disposable copy after explicit approval.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
