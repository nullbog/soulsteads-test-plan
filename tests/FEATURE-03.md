---
type: "Soulsteads Test Case"
title: "FEATURE-03: Challenge regression"
description: "Executable Soulsteads test case FEATURE-03."
tags: ["soulsteads", "test-case", "20-feature-expectations", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "FEATURE-03"
x-soulsteads-source: "journeys/20-feature-expectations.md"
x-soulsteads-phase: "20-feature-expectations"
x-soulsteads-order: 100
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["FEATURE-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Affected product and original regression fixture"]
x-soulsteads-role: "Original user role and independent retester"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# FEATURE-03: Challenge regression

Source: [journeys/20-feature-expectations.md](../journeys/20-feature-expectations.md)

Depends on: [FEATURE-02](FEATURE-02.md)

**User job:** Prevent known friction returning

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Affected product and original regression fixture

**Role:** Original user role and independent retester

**Severity:** P1

### Preconditions / fixtures

- Existing known-failure/challenge map at recorded revision, exact candidate/release, disposable actual product fixtures and corresponding previously observed results.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. List known challenge IDs and prior observed build/result, distinguishing desired features from reproduced defects
2. Select corresponding executable test and establish same fixture/prerequisite/control lane
3. Re-run actual user entrypoint and observe exact prior failure condition or successful outcome; capture positive and negative control where applicable
4. Compare previous vs candidate output/role/version, classify resolved, persists, regression or blocked with reason
5. Verify any previously passing primary path still succeeds and do not mark fixed from docs alone
6. Update result matrix and independent review; unresolved/blocked entries stay visible in release gate

### Expected results

1. Each challenge has an identifier, earlier build, observed outcome and classification as a defect or desired capability.
2. The selected case recreates the original roles, data and control conditions closely enough to compare outcomes.
3. The exact trigger produces a recorded result. Where applicable the control still follows the intended successful path.
4. The comparison ties the candidate result to the prior build and labels its status with evidence for that classification.
5. The previously working primary task still completes. A resolution requires observed behavior on the candidate build.
6. The review records the decision and supporting artifacts. Persistent, regressed and blocked challenges remain visible to the release owner.

### Negative / recovery cases

- Repeat the exact earlier failure on a clean baseline and the candidate. A changed prerequisite or fixture is recorded separately from a verified correction.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every challenge result tied to exact build and actual entrypoint evidence
- Known failures shrink or remain explicit; no hidden skipped or claimed resolved test
- Regressions identified against same fixture and prior baseline

### Fail criteria

- Challenge silently removed/changed without evidence or unsupported lane marked pass
- Regression reintroduced unreported; source candidate proof advertised as released
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Prior result and exact retest links, build/digest, actual success/failure screenshots and matrix.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
