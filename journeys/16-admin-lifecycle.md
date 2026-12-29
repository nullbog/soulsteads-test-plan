---
type: "Test Journey"
title: "Admin lifecycle"
description: "Soulsteads test plan concept: Admin lifecycle."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/16-admin-lifecycle.md"
---

# Admin lifecycle

## ADMIN-01: Team deployment guide

**User job:** Deploy for a small team safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Website and selected deployment

**Role:** New deployment operator and second team member

**Severity:** P0

### Preconditions / fixtures

- Clean supported disposable host or user account plus second authorized test user/agent; documented release-first deployment route, loopback or approved private TLS path only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Read actual release docs first and record platform, dependency, auth and shared-team limitations.
2. Install with approved supported path and verify executable/service identity and first console operation.
3. Keep default loopback or use documented approved private route; separately verify actual access and normal product sign-in from second test device if offered.
4. Invite/register second test identity using documented scoped role, or explicitly record single-operator limitation.
5. Complete one harmless shared issue/review or supported single-user control and record actual role boundaries and recovery instructions.

### Expected results

1. The guide identifies a supported platform, required services, sign-in method and limits on adding users for this exact release.
2. The installed executable matches the selected release. The owning service responds and the operator completes the first documented console action.
3. The permitted origin prompts for the intended sign-in. A second device qualifies only after it opens the approved route and completes that sign-in.
4. The invited user receives the specified role and no extra controls. A single-owner product has an explicit limitation in the deployment notes.
5. The job history attributes the action to the correct user. The guide identifies who can recover access and what state must be saved.

### Negative / recovery cases

- Omit one documented prerequisite in an empty fixture. Setup identifies that dependency and can resume once it is available without duplicate registrations.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Deployment guide produces expected installed build and usable app
- Private/local access and product auth are distinguished, no unsupported sharing claim
- Second identity completes actual supported role or documented product limitation

### Fail criteria

- Install/service result assumed from command exit only
- Team-ready claim unsupported by actual roles, broad credential sharing, or unsafe exposure
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact public paths, release receipts, local/private access result, identity roles and real harmless task evidence.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ADMIN-02: Backup/restore drill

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

## ADMIN-03: Upgrade/rollback drill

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

## ADMIN-04: Audit export

**User job:** Answer who approved what

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Gateway, Forge, Workboard

**Role:** Authorized audit exporter and reviewer

**Severity:** P1

### Preconditions / fixtures

- Actual harmless fixture workflow with known owner, approver/reviewer, decision and timestamp; supported export surface; no real external publish.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create one benign local job and record actual review/decision and result through ordinary UI.
2. Locate audit/history and any supported export; record available format and scope.
3. Export into private test evidence location only if supported and compare visible actor, object ID, time, decision and result.
4. Review output for private fields and retain sanitized copy; compare against native record and note unsupported fields.
5. Reopen completed job and verify exported evidence can identify it without relying on secret values or unexplained references.

### Expected results

1. The local job has a stable ID and the recorded actor, decision, time and final result.
2. The history shows the selected action. The operator can tell which fields, roles and time span the export covers or see that export is unsupported.
3. The private export can be read in its advertised format and its entries agree with the selected decision.
4. The sanitized copy preserves the record identity and outcome without secrets. Any missing fields have an explicit explanation.
5. A reviewer can use the exported identifier to locate the same final job and match its decision without separate private context.

### Negative / recovery cases

- Export a time range with no events, then include one known fixture action. Only the second report contains the matching redacted event and timestamp.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Audit/history attributes exact identity, action, outcome and time
- Supported export is readable and corresponds to actual record
- Redacted copy retains useful references without secrets

### Fail criteria

- Result or actor ambiguous, export mismatch or missing advertised export
- Sensitive material retained in shared evidence
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Job/decision ID, history screenshot, local sanitized export and field comparison; no external sending.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
