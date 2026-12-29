---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-07: Full report and known failures"
description: "Executable Soulsteads test case HARNESS-RUN-07."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-07"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 155
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-06"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Harness", "Test Plan"]
x-soulsteads-role: "Release reviewer reconciling the manifest and individual results"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-07: Full report and known failures

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-06](HARNESS-RUN-06.md)

**User job:** Decide release readiness

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Test Plan

**Role:** Release reviewer reconciling the manifest and individual results

**Severity:** P0

### Preconditions / fixtures

- Local run batches with deterministic fixture outcomes: pass, fail, blocked, skipped/not run and known baseline finding, each tied to named test IDs.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Collect structured results and compare all expected IDs with the plan manifest before aggregation.
2. Aggregate by product, severity, status and execution lane; explicitly enumerate unexecuted and blocked cases with reason.
3. Compare current failing cases against the documented known-failure baseline using criteria and exact build, not title similarity alone.
4. Apply documented release gate: record decision for required failed, blocked and outstanding human-gated cases.
5. Open representative linked artifacts and check that totals, regressions, baseline issues and final disposition agree; preserve original results.

### Expected results

1. The result inventory reconciles every expected case ID against the plan manifest, including omissions and duplicate reports.
2. Aggregated counts agree with the underlying case outcomes by product, severity, status and execution lane, with reasons for blocked or unexecuted cases.
3. Each known failure or regression classification identifies the matching evidence, criterion and build rather than relying on the case title.
4. The release gate records a disposition for required failures, blocked evidence and outstanding human decisions in accord with its stated criteria.
5. Sample artifacts open successfully and reconcile the totals, baseline comparisons and final release decision to the original result records.

### Negative / recovery cases

- Duplicate one result in a scratch report input and omit another required case. The report comparison identifies both IDs and keeps release qualification pending until the results reconcile.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every expected test is accounted for once with explicit status.
- Known failures, regressions, severity and human decisions are clearly distinguishable.
- Gate result follows documented conditions and does not claim readiness when required evidence is missing.

### Fail criteria

- Skipped or blocked cases are hidden from denominator or reported passed.
- Baseline failure silently waived, totals inconsistent or gate decision unsupported.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Manifest/result ID diff, summary counts, baseline comparison, release-gate rationale and evidence links.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
