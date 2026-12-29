---
type: "Soulsteads Test Case"
title: "OPS-DETAIL-01: Upgrade and rollback"
description: "Executable Soulsteads test case OPS-DETAIL-01."
tags: ["soulsteads", "test-case", "26-upgrade-backup-observability", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "OPS-DETAIL-01"
x-soulsteads-source: "journeys/26-upgrade-backup-observability.md"
x-soulsteads-phase: "26-upgrade-backup-observability"
x-soulsteads-order: 164
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard", "Forge", "Skillstore", "Agent Home", "Gateway", "Messaging"]
x-soulsteads-role: "Release operator comparing exact old and new builds against retained test data"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# OPS-DETAIL-01: Upgrade and rollback

Source: [journeys/26-upgrade-backup-observability.md](../journeys/26-upgrade-backup-observability.md)

**User job:** Upgrade without fear

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager, Workboard, Forge, Skillstore, Agent Home, Gateway, Messaging

**Role:** Release operator comparing exact old and new builds against retained test data

**Severity:** P0

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Install prior release
2. Create data
3. Upgrade
4. Rollback/restore

### Expected results

1. The prior release starts in the disposable environment and its installed executable reports the expected version.
2. The baseline fixture records are visible with stable IDs, timestamps and known data suitable for comparison.
3. The upgraded release starts at the intended version and opens the same fixture objects with their recorded contents and history.
4. The documented rollback or restore brings up the intended prior version and returns the baseline fixture data to a usable state.

### Negative / recovery cases

- For a disposable unsupported upgrade fixture, confirm the documented refusal before continuing. Read back the seeded object in the original build and record whether the supported recovery path preserves it.
- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Data preserved
- Rollback path clear

### Fail criteria

- Data loss

### Blocked criteria

- Missing suitable prior release/new artifact, no supported transition/rollback method, no verified backup or owner consent to change disposable environment.

### Evidence

- Installed binary path and actual release/commit/digest for each stage, record IDs before/after, upgrade/rollback receipts and smoke result.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop the disposable upgraded/restored service; retain backup separately and remove only approved test directories.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
