---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-02: Scoped Harness profiles"
description: "Executable Soulsteads test case HARNESS-RUN-02."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-02"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 150
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture owner and separate worker and read-only reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-02: Scoped Harness profiles

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-01](HARNESS-RUN-01.md)

**User job:** Run agents safely

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness

**Role:** Fixture owner and separate worker and read-only reviewer

**Severity:** P0

### Preconditions / fixtures

- Disposable Harness configurations for coordinator, worker, browser operator and reviewer; local fixture workspace, harmless read/write files and independent role identities. No real credentials.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create separate profiles using the supported configuration mechanism; record model fixture, workspace and intended role per profile without credential values.
2. Inspect each profile’s effective capabilities and compare them against the assigned fixture task and review-only needs.
3. Run a harmless permitted action for each role; confirm its expected receipt or output in the assigned workspace.
4. Confirm role restrictions through the documented capability display or supported permission-check UI. Record whether mutation controls are absent for the reviewer; do not conduct penetration testing.
5. Sign out or close each profile using its normal flow, then reopen the reviewer and verify its read-only role and visible evidence remain consistent.

### Expected results

1. The separate profiles identify their assigned model fixture, workspace and role, with credential values omitted from the evidence.
2. The displayed grants match each role's assigned scope and the distinct review profile shows read-only capability.
3. Each role produces the expected allowed receipt or read output in its intended workspace.
4. The capability or permission view shows the reviewer's mutation restrictions and any relevant unavailable control.
5. Closing and reopening the reviewer retains its identifiable role and the recorded evidence can still be inspected within that scope.

### Negative / recovery cases

- Close the worker attachment and reopen only the reviewer profile against the same fixture evidence. Capability display still omits mutation grants and the prior worker receipt remains inspectable.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Profiles have role-specific capabilities sufficient for their stated tasks.
- Reviewer is a distinct read-only role; no general production credential or shell grant is needed.
- Allowed actions and capability boundaries are visible in normal UI or documented status.

### Fail criteria

- Roles share broad privileges or production credentials unnecessarily.
- Reviewer role or scope is ambiguous, or the operator cannot verify the effective profile.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Redacted profile/capability summary, assigned tasks and harmless receipts, screenshots or status for each role.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
