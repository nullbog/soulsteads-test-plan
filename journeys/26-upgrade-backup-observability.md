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

## OPS-DETAIL-02: Backup restore drill

**User job:** Recover team state

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Forge, Skillstore, Agent Home, Gateway, Manager

**Role:** Backup operator restoring an isolated snapshot and exercising restored apps

**Severity:** P0

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Backup all products
2. Delete disposable state
3. Restore
4. Run smoke jobs

### Expected results

1. Each supported product backup returns an artifact or receipt whose identity, schema or version and expected scope can be checked.
2. The explicit fixture cleanup removes only the selected disposable data, with the protected backups still readable.
3. Restoring from the recorded artifacts recovers the intended service identities, fixture records and associated evidence.
4. The restored products complete their selected smoke jobs and the resulting fixture state matches the baseline data it should have retained.

### Negative / recovery cases

- Select a deliberately incomplete disposable backup set. Verify the missing artifact is identified before claiming restoration; repeat with the verified full set and complete a smoke operation using a restored object.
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

**Products:** Manager, Messaging, Workboard, Forge, Gateway, Model Router

**Role:** Operator preparing a sanitized diagnostic handoff for an affected fixture

**Severity:** P1

### Preconditions / fixtures

- Actual installed build with supported local fixtures; one harmless form error, one stopped fixture service and deterministic local backend error.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record baseline service and visible correlation/object IDs for successful harmless action.
2. Trigger ordinary fixture form validation and compare message with supported diagnostic details.
3. Observe stopped fixture service or known model error; capture exact visible failure and expected remediation.
4. Locate documented logs/diagnostics/metrics/export only where offered and correlate timestamps and object IDs.
5. Restore fixture, perform harmless retry and create local sanitized support summary with build, expected/actual and recovery result.

### Expected results

1. The harmless successful action provides a baseline result and identifiers that can be matched to service evidence.
2. Validation identifies the offending fixture field, and its associated diagnostic provides the supported reason without exposing sensitive context.
3. The unavailable service or model produces an identifiable error and guidance that applies to the observed problem.
4. Available diagnostics link to the actual object and time window. Unsupported exports or metrics are marked separately.
5. After restoration, the valid retry succeeds and the sanitized support summary records build, expected and observed behavior, and recovery outcome.

### Negative / recovery cases

- Stop a single disposable dependency and correlate the visible failure with that operation's object and timestamp. After a documented restart, confirm a harmless retry succeeds and the support summary keeps the failure and recovery separate.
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

**Products:** Workboard, Forge, Skillstore, Manager

**Role:** Tester measuring declared fixture loads on the specified device lane

**Severity:** P2

### Preconditions / fixtures

- Supported desktop and mobile viewport/device, known fixture volumes, recorded machine/browser/build; predeclared product-approved latency budgets or exploratory thresholds.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Declare dataset sizes, operations and expected budgets before measuring; explicitly label any provisional targets.
2. Open actual board/catalog/activity view on cold session, record time to first usable content.
3. Repeat known search and detail selection across several runs at fixture volume; record elapsed and count actual responses.
4. Repeat equivalent path on narrow viewport or real phone where available and record device/network.
5. Summarize median/range, slow operations, timeout/partial results and any evidence of unbounded data UI, comparing to declared targets.

### Expected results

1. A recorded pre-test baseline identifies data volume, task operations, timing boundaries and any provisional targets.
2. The first usable cold-start view has a captured elapsed time with its measured build, fixture and status.
3. Repeated searches and detail opens return the correct target and count, each with its own measured latency or failure.
4. The equivalent compact or physical-device path is measurable and attributed to its actual viewport, device and network lane.
5. The summary compares observed median, range, failures and partial loads with the declared targets, including any unusable controls or unbounded data behavior.

### Negative / recovery cases

- Record one intentionally throttled fixture run with its actual timeout or partial state. Restore the original lane and measure the same known query again without discarding the slow result or miscounting the records.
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

**Products:** Manager, Workboard, Messaging, Forge, Gateway, Skillstore, Model Router

**Role:** Operator isolating an approved dependency interruption on disposable services

**Severity:** P0

### Preconditions / fixtures

- Isolated supported suite with one harmless workflow and planned temporary loss of one local fixture dependency at a time; explicit approval for controlled test lifecycle changes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Establish successful baseline and record fixture task/queue identities and persisted record.
2. Pause one designated disposable dependency using documented lifecycle controls, not production services.
3. Observe product status and clear explanation; check unaffected fixture product and record pending work state.
4. Restore dependency with supported restart, verify documented recovery/queue behavior and compare original object identity.
5. Complete or explicitly abandon harmless pending fixture according to supported recovery, then repeat independently for another dependency if authorized.

### Expected results

1. The normal run completes, and the task, queue, stored object and baseline evidence share stable fixture identities.
2. Only the designated disposable dependency changes lifecycle state, as shown by its documented status or control output.
3. Dependent work shows its exact pending or failure state and useful recovery guidance, while the independent fixture produces its expected result.
4. Restoration updates the dependency's health and applies the documented queue behavior to the same original task or object.
5. The pending task reaches its supported terminal state or is explicitly abandoned with durable evidence. Any additional authorized exercise has its own independent baseline.

### Negative / recovery cases

- During a designated fixture dependency stop, check that the affected operation exposes its pending or failed state and an independent fixture still completes. After restart, reconcile the original object ID and all pending work.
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

**Products:** Manager, Workboard, Messaging, Forge, Gateway, Skillstore, Agent Home

**Role:** Data owner reviewing a scoped export and disposable deletion

**Severity:** P0

### Preconditions / fixtures

- Dedicated disposable account/project/skill/run with clearly named fixture records; documented export/retention/deletion policies, separately tested supported products; explicit owner deletion consent.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record fixture records, owning identities, references and advertised retention/export/delete capabilities.
2. Export supported records privately, validate scope and readability; preserve separate control record.
3. Review exact deletion/offboarding target and documented consequences, backup limits and retained historical audit before approval.
4. After specific owner consent, use documented operation only on selected disposable record, verify visible outcome and normal access/list view.
5. Check ordinary historical reference behavior, retained audit and unaffected control; record unsupported deletion or retention periods rather than assuming global erasure.

### Expected results

1. The initial inventory identifies the exact fixture objects, their owners and references, with supported retention, export and deletion capabilities recorded.
2. The private export opens and contains the selected scope and content, and the control record is identifiable independently.
3. The review specifies the exact target, ordinary access effect, backup limitations and historical audit retention before the decision.
4. With defined consent, the supported action records the outcome for the selected fixture. Its normal access or list view follows the declared retention behavior.
5. Historical references show the documented retained or missing state, audit reflects the actual operation, and the unrelated control is intact.

### Negative / recovery cases

- Cancel the deletion preview for the selected fixture and reopen its ordinary view. The record and historical references remain accessible, and a separate approved deletion later affects only its named target.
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

**Products:** Manager, Workboard, Messaging, Forge, Gateway, Skillstore, Agent Home, Agent Computer, Harness, Model Router

**Role:** Release verifier installing an official artifact in a clean disposable account

**Severity:** P0

### Preconditions / fixtures

- Public release asset and official installer path by actual supported product/platform; clean isolated install fixture; published checksum/manifest and notices where offered.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record exact product version, tag/commit, release URL, advertised asset/platform and official installer source before download.
2. Retrieve official published artifact and compare real digest against published checksum/manifest, noting signature/SBOM only when explicitly provided.
3. Compare release asset name/version and documented install route with website/catalog, distinguishing source-only previews.
4. Run approved supported clean-install path on disposable user, verify exact actual binary path/digest and reported app version; confirm printed success receipt not just pipeline exit.
5. Complete harmless first operation and record any existing artifact/refusal, missing platform or provenance gap; do not qualify absent artifacts.

### Expected results

1. The release record identifies one exact published version, asset, platform, official source and manifest before retrieval.
2. The downloaded artifact digest matches the official value. Any observed signature or SBOM is tied to the exact asset that offered it.
3. The asset name and install path agree with the website or catalog for that release, with source-only and published paths distinguishable.
4. Clean installation produces the expected receipt and executable at the resolved path, with digest and reported version verified against the release evidence.
5. The actual first operation succeeds or gives a precise supported refusal. Missing artifacts or provenance gaps remain explicit blockers.

### Negative / recovery cases

- Compare a separate truncated fixture archive with the published checksum before invoking the installer. Record the mismatch and absence of any install receipt, then test the complete official artifact in the clean lane.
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

**Products:** Workboard, Forge, Gateway, Manager

**Role:** Keyboard or assistive-technology user comparing the same fixture event across locales

**Severity:** P1

### Preconditions / fixtures

- Actual supported product dashboards and fixture schedule/run/approval with explicit UTC timestamp and sample dates; desktop, emulated mobile and physical device as available; ordinary locale modes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record exact fixture UTC/offset timestamp and product build, locale/timezone/device for a known run/issue/decision.
2. Compare displayed time and age across relevant header/detail/list/export surfaces; verify displayed zone or documented convention.
3. Use supported device timezone/locale change in test browser, compare displayed same event with original timestamp; ensure number/date formats readable.
4. Complete one benign primary action using keyboard only, inspect meaningful focus and controls at zoom and narrow viewport.
5. Where available use actual assistive technology to observe role/status announcements; label emulation and untested lanes independently.

### Expected results

1. The baseline evidence identifies one exact event and timestamp with its tested build, device, timezone and locale.
2. Each supported presentation maps to the same event instant with an explicit or documented timezone and understandable freshness.
3. Changing locale or timezone preserves event identity and instant while rendering the date, numbers and labels in the supported readable convention.
4. The keyboard-only fixture operation produces its expected result with meaningful focus and reachable controls at both zoom and narrow width.
5. Actual assistive technology announces the observed role and status where available. Emulated or unavailable lanes have separate evidence labels.

### Negative / recovery cases

- Switch locale and timezone on the same fixture without generating a new event. Verify its stable ID and underlying timestamp, then return to the original locale and confirm both time display and keyboard focus remain usable.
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
