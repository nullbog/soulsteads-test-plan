---
type: "Soulsteads Test Case"
title: "DOC-DETAIL-02: Error message quality"
description: "Executable Soulsteads test case DOC-DETAIL-02."
tags: ["soulsteads", "test-case", "28-docs-examples-and-support", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "DOC-DETAIL-02"
x-soulsteads-source: "journeys/28-docs-examples-and-support.md"
x-soulsteads-phase: "28-docs-examples-and-support"
x-soulsteads-order: 179
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["DOC-DETAIL-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["All products exposing diagnostics"]
x-soulsteads-role: "User correcting an invalid fixture setting"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# DOC-DETAIL-02: Error message quality

Source: [journeys/28-docs-examples-and-support.md](../journeys/28-docs-examples-and-support.md)

Depends on: [DOC-DETAIL-01](DOC-DETAIL-01.md)

**User job:** Recover from failures

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** All products exposing diagnostics

**Role:** User correcting an invalid fixture setting

**Severity:** P1

### Preconditions / fixtures

- Disposable supported builds and normal invalid field/missing prerequisite/unavailable local service fixtures; no real password or provider account required.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Choose ordinary documented recoverable user error and record exact app, role and input category without secrets.
2. Observe actual user-facing message and record cause category, affected object and next action.
3. Follow documented safe remediation on fixture, preserving prior state and security settings.
4. Retry normal harmless operation and verify actual expected outcome; distinguish successful fix from transient message disappearance.
5. Compare error/recovery across chosen UI and supported CLI path and cite exact builds, recording any message that remains unclear.

### Expected results

1. The fixture record contains a reproducible input category, role and expected operation without private values.
2. The message identifies the affected object and cause and gives a specific next action within the user's authority.
3. The correction preserves prior records, permissions and access policy. Only the named missing input or setting changes.
4. The retry produces the intended receipt or visible outcome once. The preceding error can still be explained.
5. Both interfaces identify the same cause and offer compatible recovery. Any unclear wording is cited with its build and location.

### Negative / recovery cases

- Correct only the field named in the diagnostic. The next check succeeds without discarding unrelated saved values or revealing secret input.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Message names affected object/cause and a practical documented next step.
- Remediation returns genuine expected result without unexpected state loss.
- Errors preserve safe detail, no raw secret or misleading recovery.

### Fail criteria

- Opaque stack/code with no understandable guidance, or generic error contradicting fixture.
- Recovery does not fix operation, destroys unrelated state or advises weakening protection.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact redacted error text/screens, fixture reason, documented recovery reference, before/after observed result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
