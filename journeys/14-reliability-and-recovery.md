---
type: "Test Journey"
title: "Reliability and recovery"
description: "Soulsteads test plan concept: Reliability and recovery."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/14-reliability-and-recovery.md"
---

# Reliability and recovery

## REL-01: Service down and stale state

**User job:** Know what is broken and what is safe

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual supported local Workboard/Forge/Gateway/Router and optional Manager; known benign fixture record and explicit permission to pause only test service.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record native product state and corresponding Manager observation for one unique fixture record.
2. Stop one disposable service by documented owner control; monitor ordinary native UI and Manager observation through expected refresh interval.
3. Verify unavailable or stale status and last successful observation are distinguished from empty/healthy state.
4. Restore service using its supported lifecycle path; re-open same object and verify original data and outstanding task state.
5. Complete the harmless task once and compare receipt/state against baseline; repeat in independent lanes for each supported service.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Unavailable, stale and empty states clearly distinguishable
- Recovered status and native record match same object/instance
- No duplicate completion or silent loss; unsupported monitoring labeled

### Fail criteria

- Stale data remains labelled current or healthy without explanation
- Recovery duplicates work, loses record, or requires undocumented unsafe action
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-service actual before/outage/recovery UI, last-observed timestamps, record and receipt IDs, service lifecycle evidence.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## REL-02: Model/tool failure

**User job:** Recover from model timeout/tool error

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual supported Harness/Messaging build and isolated deterministic local model/tool fixture with a harmless predetermined timeout or error and unique text result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Run known-good harmless turn to establish actual transcript and progress baseline.
2. Choose the local fixture failure mode; start a new bounded turn and wait through the documented timeout or expected failure handling.
3. Inspect visible waiting/error category and available ordinary retry/cancel instructions; verify previous successful turn remains visible.
4. Restore healthy fixture service and use one documented recovery choice, recording whether failed task resumes or new task starts.
5. Confirm resulting message/task status and compare local artifact or Workboard evidence IDs; no duplicate effect.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Failure category distinguishes model/tool issue from completion
- Recovery action is explicit and preserves prior history or documented limits
- Restored fixture produces actual expected result once

### Fail criteria

- Silent indefinite waiting or false completed status
- Prior evidence disappears, wrong task resumes or duplicate result is shown
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact app/backend build, timestamped progress/failure and recovery screenshots, local fixture markers and transcript/evidence IDs.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## REL-03: Claim lease expiry

**User job:** Recover abandoned work

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Disposable Workboard with a benign issue, two explicit test worker identities and documented lease support; no real team work.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create fixture issue and record initial owner/claim state.
2. Claim through supported worker flow; verify visible claim owner and lease information against documented behavior.
3. Allow the fixture worker to stop or its lease to lapse under normal test configuration; observe expiry state within documented interval.
4. Use the supported owner reclaim/reassignment path for the second test worker, preserving historical attribution.
5. Complete the harmless task and independently review evidence; compare final owner, claim and status with the actual record.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Initially claimed issue shows an identifiable worker and lease state
- Abandoned claim has documented visible recovery path and correct new owner
- Historical evidence and final review preserved

### Fail criteria

- Issue remains indefinitely stuck beyond documented expiry without recovery direction
- Multiple workers shown with conflicting ownership or prior evidence silently removed
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Issue/worker IDs, timestamps and lease state before/after expiry, reclaim receipt and reviewed completion.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## REL-04: Duplicate trigger/idempotency

**User job:** Avoid duplicate jobs/actions

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Isolated supported Forge, Workboard and optional local-only Gateway benign fixture; ordinary documented duplicate/retry behavior and uniquely designated fixture operation, no outside effects.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record available documented retry/idempotency behavior and create one harmless fixture request.
2. Complete normal supported action and capture operation receipt and number of resulting records.
3. Use the ordinary documented retry or repeated submission path for the same test operation; record visible status.
4. Refresh owning product and compare resulting issue/run/decision records against the original receipt and expected documented behavior.
5. If product allows distinct repeat action, run separately labelled benign control to distinguish intended repeat from duplicate.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Same-operation retry is clearly reported or has documented safe result
- Visible records and receipts agree with actual benign fixture outcome
- Distinct intended repetition not confused with accidental duplicate

### Fail criteria

- Silent unintended duplicate record/effect
- Product indicates suppressed/completed retry without corresponding truthful state
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Original and retry receipt IDs, resulting count, timestamped UI status and separately labelled repeat control.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
