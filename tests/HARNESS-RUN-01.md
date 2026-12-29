---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-01: Manifest completeness"
description: "Executable Soulsteads test case HARNESS-RUN-01."
tags: ["soulsteads", "test-case", "harness", "static"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-01"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 149
x-soulsteads-automation-class: "static"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["manifest", "validation-log"]
x-soulsteads-products: ["Harness", "Test Plan"]
x-soulsteads-role: "Test Plan repository maintainer checking the generated inventory"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-01: Manifest completeness

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

**User job:** Turn plan into executable tasks

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Test Plan

**Role:** Test Plan repository maintainer checking the generated inventory

**Severity:** P0

### Preconditions / fixtures

- Clean checkout of the exact plan SHA, Python version, generated tests and manifest output directory; no agent execution required.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Run the repository-documented manifest builder against the checkout; record its exit code and generated path.
2. Enumerate named source headings and independently compare their unique IDs with manifest entries, generated case files and the index.
3. Resolve each dependency against that inventory and check graph ordering; inspect a representative manual-gate, browser, contract and standalone product case.
4. Compare each representative source case with its generated steps, pass/fail/blocked criteria and human gate; rerun generation and compare bytes or documented volatile fields.
5. Report counts for missing, duplicated, orphaned and unresolved entries, rather than merely reporting a successful script exit.

### Expected results

1. The manifest builder exits successfully and reports a manifest that can be opened at the generated path.
2. Every unique source case ID has one manifest entry, one generated case and one index reference. Extra or duplicate IDs are identified explicitly.
3. All dependencies resolve to known cases and have a valid execution order. The sampled gate, browser, contract and standalone cases retain their distinct requirements.
4. The generated samples preserve source actions, their paired expected results, criteria and human gates. Regeneration at the same checkout produces matching bytes apart from documented volatile fields.
5. The completeness report lists the actual counts of missing, duplicate, orphaned and unresolved entries, including zeros for each clear category.

### Negative / recovery cases

- Omit one generated concept from a scratch comparison inventory and verify the missing case ID is named by the completeness check. Regenerate and verify the source ID resolves again exactly once.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every named case maps to exactly one manifest/index case; no unresolved dependency or cycle.
- Representative generated cases preserve intent, actions, criteria and gates.
- Regeneration is reproducible at the same plan SHA.

### Fail criteria

- An omitted or duplicated ID, orphaned generated case, unresolved dependency or cycle.
- Generated action classes or human gates disagree with canonical test content.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Plan SHA, Python version, invocation/exit status, manifest and generated-case hashes, ID comparison and dependency report.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
