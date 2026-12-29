---
type: "Soulsteads Test Case"
title: "ADMIN-02: Backup/restore drill"
description: "Executable Soulsteads test case ADMIN-02."
tags: ["soulsteads", "test-case", "16-admin-lifecycle", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ADMIN-02"
x-soulsteads-source: "journeys/16-admin-lifecycle.md"
x-soulsteads-phase: "16-admin-lifecycle"
x-soulsteads-order: 80
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["ADMIN-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["All stateful products"]
x-soulsteads-role: "Backup operator and independent restore reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ADMIN-02: Backup/restore drill

Source: [journeys/16-admin-lifecycle.md](../journeys/16-admin-lifecycle.md)

Depends on: [ADMIN-01](ADMIN-01.md)

**User job:** Restore state after loss

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** All stateful products

**Role:** Backup operator and independent restore reviewer

**Severity:** P0

### Preconditions / fixtures

- Disposable previous-release/source fixture with known harmless records, isolated restore directory and test credentials; supported backup and restore guide.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Seed one representative issue/run/skill/config record per supported product; record object IDs and expected state.
2. Take documented backup and inspect success receipt, readable manifest and required components without exposing secret content.
3. Prepare separate disposable restore instance or state directory, leaving original active data untouched; confirm chosen backup is the expected one.
4. Restore via documented process and start supported fixture service, satisfying local sign-in requirements as documented.
5. Compare original and restored record identities, status/history and perform harmless first operation; retain separate original control.
6. If approved clean up only the dedicated disposable restore instance and verify original fixture remains intact.

### Expected results

1. Each baseline entry has a unique ID, content marker, state and history count for later comparison.
2. The backup has a successful receipt, readable inventory and all required data stores for the selected product.
3. The restore destination is separate and empty. The chosen snapshot identity matches the receipt and the original instance remains unchanged.
4. The restored product starts from that destination and accepts the documented owner sign-in or recovery path.
5. Restored objects have the recorded IDs, values and history. A new harmless operation succeeds in the restored copy without modifying the original.
6. The disposable restore instance is gone or its retention is documented. The original still opens its unchanged fixture.

### Negative / recovery cases

- Restore a deliberately incomplete copy into a fresh directory. Validation identifies the missing component before cutover and the original fixture remains usable.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Backup receipt names scope/version and restore prerequisites
- Separate restored instance recovers expected records and usable authentication boundary
- Original unaffected; unsupported data scope explicitly identified

### Fail criteria

- Backup success assumed without restore or wrong version quietly accepted
- Missing records, exposed credentials, or original data unexpectedly modified
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Backup manifest/receipt and state IDs, original versus restored readback, actual first operation and cleanup confirmation.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
