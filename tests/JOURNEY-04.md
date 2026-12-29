---
type: "Soulsteads Test Case"
title: "JOURNEY-04: Broken suite recovery"
description: "Executable Soulsteads test case JOURNEY-04."
tags: ["soulsteads", "test-case", "10-recovery-privacy-and-release-truth", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOURNEY-04"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "10-recovery-privacy-and-release-truth"
x-soulsteads-order: 40
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOURNEY-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager and the selected application"]
x-soulsteads-role: "Host operator and application owner"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOURNEY-04: Broken suite recovery

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

Depends on: [JOURNEY-02](JOURNEY-02.md)

**User job:** Recover when suite pieces break.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager and the selected application

**Role:** Host operator and application owner

**Severity:** P0

### Preconditions / fixtures

- Dedicated isolated full suite fixtures with seeded issue, chat transcript and harmless local run/pending mock decision. All failures scoped to owned disposable services and documented operations.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record known-good real UI states and IDs, service health versus actual first operation
2. Stop only disposable Workboard or known fixture service; inspect Manager/native error, stale state and retained last observation. Restore and reopen same issue
3. Exercise a documented benign invalid Manager resource path and restore prior valid fixture; compare changed finding and real native response
4. Use ordinary fixture key/approval lifecycle through supported owner UI, observe clear expired/revoked status, follow documented recovery without broadening access
5. Restart Forge/Router/Messaging test services individually with existing state; reload UI and compare retained records and next action
6. Retry only safely recoverable fixture operation and count effects/receipts; independently reconcile final job/evidence

### Expected results

1. Each ID opens the intended record. The baseline pairs the service observation time with a successful operation in the owning product.
2. The stopped service becomes unavailable or stale within its refresh interval. The restored issue retains its ID, state and evidence.
3. The invalid path produces a resource-specific finding. Restoring the original path clears that finding on refresh and the native check succeeds.
4. The owner sees why the operation cannot proceed. Recovery restores only the previous scope and preserves the original decision history.
5. Each product reopens the prior workflow, route or conversation. Pending work remains distinguishable from completed work.
6. Exactly one intended effect exists. Its receipt resolves to the target job and the final evidence agrees with that job.

### Negative / recovery cases

- Stop the selected disposable service, refresh Manager and try the native action. An unavailable status must replace success until the same fixture responds again.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every failure names affected product/object and recovery, stale vs current clear
- Existing issue/transcript/run remains or supported retention caveat explicit
- Recovered actual operation succeeds without duplicate effects or widened authority

### Fail criteria

- Generic error and false green with no next action; missing work silently
- Duplicate evidence/run/action or recovery requires unauthorized policy/permission change
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-failure exact build, before/outage/repair screenshots and same object IDs, scoped receipts and independently observed final result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
