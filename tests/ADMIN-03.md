---
type: "Soulsteads Test Case"
title: "ADMIN-03: Upgrade/rollback drill"
description: "Executable Soulsteads test case ADMIN-03."
tags: ["soulsteads", "test-case", "16-admin-lifecycle", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ADMIN-03"
x-soulsteads-source: "journeys/16-admin-lifecycle.md"
x-soulsteads-phase: "16-admin-lifecycle"
x-soulsteads-order: 81
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["ADMIN-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["All installations under upgrade"]
x-soulsteads-role: "Release operator and rollback reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ADMIN-03: Upgrade/rollback drill

Source: [journeys/16-admin-lifecycle.md](../journeys/16-admin-lifecycle.md)

Depends on: [ADMIN-02](ADMIN-02.md)

**User job:** Upgrade without breaking jobs

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** All installations under upgrade

**Role:** Release operator and rollback reviewer

**Severity:** P0

### Preconditions / fixtures

- Disposable previous-release environment with known harmless persisted records, exact old/new artifact identity, documented version transition, separate verified backup and clear owner approval for upgrade and rollback.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Record versions
2. Upgrade one product
3. Rerun JOB smoke
4. Rollback

### Expected results

1. The baseline records the running binary versions, database or state format, backup identity and one completed smoke job.
2. The selected product reports the target version and reopens the existing state. Other products retain their original versions.
3. The same job can be completed with a new fixture ID. Its receipt, rights and final output match the baseline.
4. The original version starts with compatible state, using the documented snapshot when required. Its smoke job succeeds and the rollback record accounts for any later changes.

### Negative / recovery cases

- Use a disposable copy with a deliberately unsupported upgrade path. The upgrade stops with useful guidance and the documented prior-version restore remains viable.
- Keep original backup and unaffected baseline control. If installer refuses incompatible upgrade/downgrade or configuration is unsupported, stop, retain state and follow documented restore only; do not overwrite state or force migration. Rerun same harmless job with matching acceptance record.

### Pass criteria

- Version matrix and compatibility clear

### Fail criteria

- Docs/release/main mismatch breaks journey

### Blocked criteria

- No compatible released/source pair, no supported migration or safe isolated rollback environment, backup not verified, or owner has not approved the change.

### Evidence

- Old/new/restored binary and commit/hash where available, version/compatibility matrix, backup receipt, smoke job IDs and actual record readback.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Preserve verified backup and original control; stop test service and remove only explicitly approved disposable copy.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
