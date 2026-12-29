---
type: "Soulsteads Test Case"
title: "CONTRACT-04: Skillstore package contract"
description: "Executable Soulsteads test case CONTRACT-04."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-04"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 159
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["CONTRACT-03"]
x-soulsteads-evidence: ["api-response", "log", "observed-result"]
x-soulsteads-products: ["Skillstore", "Agent Home"]
x-soulsteads-role: "Package author, independent reviewer and operator adopting the pinned fixture"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-04: Skillstore package contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-03](CONTRACT-03.md)

**User job:** Adopt reviewed skills

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Skillstore, Agent Home

**Role:** Package author, independent reviewer and operator adopting the pinned fixture

**Severity:** P0

### Preconditions / fixtures

- Skillstore stable release and any separately claimed preview build, isolated registry, harmless reviewed text-only skill versions and disposable Home/runtime.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open actual registry and identify documented package fields, author/reviewer roles and supported install route.
2. Submit harmless valid and ordinary validation-invalid fixture metadata through supported interface; verify visible acceptance/rejection and no change to accepted content.
3. Review accepted fixture version using separate role and capture its decision, version and digest.
4. Install or adopt only the reviewed fixture through documented route; inspect resulting local version/digest and verify benign sample behavior.
5. If supported, restore previous reviewed fixture version using the documented rollback path; otherwise record limitation. Compare registry receipt and installed state.

### Expected results

1. The live registry labels the documented package fields and separates author, review and install workflows.
2. The valid fixture is accepted, and the invalid fixture receives field-level validation without changing the accepted version or digest.
3. The separate reviewer records a decision for precisely the accepted version and its digest.
4. Installation identifies the reviewed version and digest in local state, and the benign sample produces the expected result.
5. Supported rollback restores the named earlier reviewed version with matching local digest and receipt. An unavailable rollback lane is recorded as a limitation.

### Negative / recovery cases

- Submit the ordinary invalid metadata fixture beside the accepted package. The registry names the invalid field, and the accepted version and installed digest continue to match the reviewed artifact.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Package validation is explicit and accepted artifact matches reviewed version.
- Installed version and receipt agree with approved content, role and behavior.
- Supported rollback restores identified reviewed version or unsupported lane is labeled.

### Fail criteria

- Rejected/unreviewed fixture is presented as approved or installed.
- Installed digest mismatches reviewed item, rollback status ambiguous or review history lost.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Package versions/digests, validation and review receipts, Home/runtime readback, rollback result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
