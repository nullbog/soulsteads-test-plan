---
type: "Test Journey"
title: "Upgrade backup observability"
description: "Soulsteads test plan concept: Upgrade backup observability."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:10:00Z"
x-soulsteads-path: "journeys/26-upgrade-backup-observability.md"
---

# Upgrade backup observability

## OPS-DETAIL-01: Upgrade and rollback

**User job:** Upgrade without fear

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Install prior release
2. Create data
3. Upgrade
4. Rollback/restore

### Negative / recovery cases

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

## OPS-DETAIL-02: Backup restore drill

**User job:** Recover team state

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Backup all products
2. Delete disposable state
3. Restore
4. Run smoke jobs

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Restore verified by jobs

### Fail criteria

- Backup unusable

### Blocked criteria

- Any necessary backup/restore feature unavailable or unverified; missing storage, version compatibility, dedicated restore target or explicit consent. Report each product blocked separately.

### Evidence

- Per-product scope/version and backup receipts, original and separate restored record readbacks, first-use smoke evidence and preserved original control.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop separate restored fixture and remove only explicitly approved disposable target; preserve verified backup and original fixture until owner-authorized cleanup.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## OPS-DETAIL-03: Observability and diagnostics

**User job:** Debug failures

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual installed build with supported local fixtures; one harmless form error, one stopped fixture service and deterministic local backend error.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record baseline service and visible correlation/object IDs for successful harmless action.
2. Trigger ordinary fixture form validation and compare message with supported diagnostic details.
3. Observe stopped fixture service or known model error; capture exact visible failure and expected remediation.
4. Locate documented logs/diagnostics/metrics/export only where offered and correlate timestamps and object IDs.
5. Restore fixture, perform harmless retry and create local sanitized support summary with build, expected/actual and recovery result.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Diagnostics correlate actual UI outcome to exact object and timeframe
- Failure reasons and remediation distinguish unavailable input/service
- Support evidence is useful, sanitized and scope/missing capabilities clear

### Fail criteria

- Sensitive data visible in shareable diagnostic artifact
- Generic/no correlation or diagnostics falsely prove a successful recovery
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Sanitized evidence bundle, timestamped UI/error and recovery, supported diagnostic fields and receipt IDs.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## OPS-DETAIL-04: Performance budgets

**User job:** Stay responsive

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Supported desktop and mobile viewport/device, known fixture volumes, recorded machine/browser/build; predeclared product-approved latency budgets or exploratory thresholds.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Declare dataset sizes, operations and expected budgets before measuring; explicitly label any provisional targets.
2. Open actual board/catalog/activity view on cold session, record time to first usable content.
3. Repeat known search and detail selection across several runs at fixture volume; record elapsed and count actual responses.
4. Repeat equivalent path on narrow viewport or real phone where available and record device/network.
5. Summarize median/range, slow operations, timeout/partial results and any evidence of unbounded data UI, comparing to declared targets.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Repeatable measurements scoped to exact build/data/device
- Budgets met or deviations explicitly identified without invented threshold pass
- Functional controls still usable under measured load

### Fail criteria

- Unbounded list or timeout blocks normal user action
- Missing measurement provenance or performance claimed from one static screenshot
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Timing table including sample count, data size and conditions; actual view status, desktop/mobile distinction and flagged budgets.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## OPS-DETAIL-05: Chaos and partial failure

**User job:** Degrade gracefully

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Isolated supported suite with one harmless workflow and planned temporary loss of one local fixture dependency at a time; explicit approval for controlled test lifecycle changes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Establish successful baseline and record fixture task/queue identities and persisted record.
2. Pause one designated disposable dependency using documented lifecycle controls, not production services.
3. Observe product status and clear explanation; check unaffected fixture product and record pending work state.
4. Restore dependency with supported restart, verify documented recovery/queue behavior and compare original object identity.
5. Complete or explicitly abandon harmless pending fixture according to supported recovery, then repeat independently for another dependency if authorized.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Partial failure is visible and does not assert healthy/finished state
- Recovery guidance matches actual supported service contract
- Recovered or unresolved task and durable evidence accounted for; no silent loss

### Fail criteria

- Corrupt/missing fixture state or duplicate completion
- Unsafe recovery instruction or unrelated product state unexpectedly affected
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-dependency baseline/outage/recovery timeline, queue and object IDs, harmless result or explicit unresolved state.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## OPS-DETAIL-06: Data retention and deletion

**User job:** Control team data

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Dedicated disposable account/project/skill/run with clearly named fixture records; documented export/retention/deletion policies, separately tested supported products; explicit owner deletion consent.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record fixture records, owning identities, references and advertised retention/export/delete capabilities.
2. Export supported records privately, validate scope and readability; preserve separate control record.
3. Review exact deletion/offboarding target and documented consequences, backup limits and retained historical audit before approval.
4. After specific owner consent, use documented operation only on selected disposable record, verify visible outcome and normal access/list view.
5. Check ordinary historical reference behavior, retained audit and unaffected control; record unsupported deletion or retention periods rather than assuming global erasure.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Deletion scope/confirmation and retention policy clear before operation
- Selected fixture state and ordinary access follow documented behavior, including explicit historical retention
- Control and unrelated data preserved; export evidence sanitized

### Fail criteria

- Wrong record or wider removal than approved
- Ghost ordinary access or unsupported complete erasure claim; misleading audit/export status
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Before/after record IDs, approved scope and receipt, sanitized export, retained-history expectations and control record.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## OPS-DETAIL-07: Release artifact integrity

**User job:** Trust installs

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Public release asset and official installer path by actual supported product/platform; clean isolated install fixture; published checksum/manifest and notices where offered.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record exact product version, tag/commit, release URL, advertised asset/platform and official installer source before download.
2. Retrieve official published artifact and compare real digest against published checksum/manifest, noting signature/SBOM only when explicitly provided.
3. Compare release asset name/version and documented install route with website/catalog, distinguishing source-only previews.
4. Run approved supported clean-install path on disposable user, verify exact actual binary path/digest and reported app version; confirm printed success receipt not just pipeline exit.
5. Complete harmless first operation and record any existing artifact/refusal, missing platform or provenance gap; do not qualify absent artifacts.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Actual downloaded digest/readiness and installed executable identity agree with official published manifest
- Official installer and catalog distinguish published and source builds/limits
- Observable first operation validates package use; provenance gap is blocked/fail

### Fail criteria

- Mismatch or unknown digest treated as verified, unsupported signature claim, or stale binary mistaken for new install
- First-use failure ignored or unpublished release described as shipped
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact release URL/tag/SHA, asset hash and manifest, install receipt/path/version, notices status and harmless operation evidence.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## OPS-DETAIL-08: Timezone locale accessibility matrix

**User job:** Serve whole team

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual supported product dashboards and fixture schedule/run/approval with explicit UTC timestamp and sample dates; desktop, emulated mobile and physical device as available; ordinary locale modes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record exact fixture UTC/offset timestamp and product build, locale/timezone/device for a known run/issue/decision.
2. Compare displayed time and age across relevant header/detail/list/export surfaces; verify displayed zone or documented convention.
3. Use supported device timezone/locale change in test browser, compare displayed same event with original timestamp; ensure number/date formats readable.
4. Complete one benign primary action using keyboard only, inspect meaningful focus and controls at zoom and narrow viewport.
5. Where available use actual assistive technology to observe role/status announcements; label emulation and untested lanes independently.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Same underlying event remains identifiable and time convention explicit across locale changes
- Numbers/date and freshness meaningful without source-code knowledge
- Primary action keyboard/zoom usable, with actual device/assistive evidence separately labelled

### Fail criteria

- Ambiguous/wrong timezone or age implies wrong order/status
- Focus/zoom hides required action or simulated lane claimed real assistive proof
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Underlying fixture timestamps, locale/device matrix, comparable screenshots, keyboard/focus and actual assistive observations.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
