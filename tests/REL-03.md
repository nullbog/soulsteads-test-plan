---
type: "Soulsteads Test Case"
title: "REL-03: Claim lease expiry"
description: "Executable Soulsteads test case REL-03."
tags: ["soulsteads", "test-case", "14-reliability-and-recovery", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "REL-03"
x-soulsteads-source: "journeys/14-reliability-and-recovery.md"
x-soulsteads-phase: "14-reliability-and-recovery"
x-soulsteads-order: 74
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["REL-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard"]
x-soulsteads-role: "Two workers and one reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# REL-03: Claim lease expiry

Source: [journeys/14-reliability-and-recovery.md](../journeys/14-reliability-and-recovery.md)

Depends on: [REL-02](REL-02.md)

**User job:** Recover abandoned work

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard

**Role:** Two workers and one reviewer

**Severity:** P0

### Preconditions / fixtures

- Disposable Workboard with a benign issue, two explicit test worker identities and documented lease support; no real team work.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create fixture issue and record initial owner/claim state.
2. Claim through supported worker flow; verify visible claim owner and lease information against documented behavior.
3. Allow the fixture worker to stop or its lease to lapse under normal test configuration; observe expiry state within documented interval.
4. Use the supported owner reclaim/reassignment path for the second test worker, preserving historical attribution.
5. Complete the harmless task and independently review evidence; compare final owner, claim and status with the actual record.

### Expected results

1. The new issue has a stable key and no active claim.
2. Only the first worker owns the claim. The UI or CLI shows the effective lease deadline or documented renewal policy.
3. Once the lease expires the first claim is no longer active. Its worker and timing remain in the history.
4. The second worker becomes the sole current claimant. The prior assignment and reassignment event remain distinguishable.
5. Review evidence belongs to the second worker's completed attempt, and the refreshed issue has the correct final status and no stale active lease.

### Negative / recovery cases

- Let one claim expire before reassignment. The original claim cannot complete the replacement worker’s assignment, and the current assignee remains visible after reload.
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
