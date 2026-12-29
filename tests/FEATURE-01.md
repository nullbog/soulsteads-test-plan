---
type: "Soulsteads Test Case"
title: "FEATURE-01: Expected feature truth"
description: "Executable Soulsteads test case FEATURE-01."
tags: ["soulsteads", "test-case", "20-feature-expectations", "static"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "FEATURE-01"
x-soulsteads-source: "journeys/20-feature-expectations.md"
x-soulsteads-phase: "20-feature-expectations"
x-soulsteads-order: 98
x-soulsteads-automation-class: "static"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["url", "screenshot"]
x-soulsteads-products: ["Website and selected product"]
x-soulsteads-role: "Capability reviewer comparing release and source"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# FEATURE-01: Expected feature truth

Source: [journeys/20-feature-expectations.md](../journeys/20-feature-expectations.md)

**User job:** Trust feature claims

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website and selected product

**Role:** Capability reviewer comparing release and source

**Severity:** P1

### Preconditions / fixtures

- Public site/READMEs and exact released packages; separately selected source/previews; all products recorded by type, no inferred UI.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. List concrete user-facing claims and first supported action for each product from public copy
2. Verify released asset/digest and actual installed build or mark library/preview release lane unavailable
3. Observe actual first action or documented interface using harmless disposable fixture; record unsupported/prerequisite blocked precisely
4. Compare current source separately and label features only observed there
5. Cross-check CLI help, live UI, website card and onboarding guide; map each claim to actual evidence
6. Record supported/early/source-only/missing/blocked matrix and proposed exact correction

### Expected results

1. Every claim links a product and public source to an observable first action.
2. The recorded asset digest and executable identify the release, or the unavailable release lane has a specific explanation.
3. Each tested claim has a reproducible result, an observed missing capability or an identified prerequisite preventing execution.
4. Source observations include their own revision. Features absent from the release are labelled source-only.
5. The comparison identifies the exact conflicting label, command or screen for any claim that lacks matching evidence.
6. Each matrix entry has one status, a linked observation and, where needed, a proposed correction that names the affected build.

### Negative / recovery cases

- Inspect an advertised capability missing from the released build. The comparison records the exact missing feature and labels its actual availability.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Claims match actual build, product type and first useful behavior
- Released and source-only capabilities distinct, missing lanes explicitly blocked
- Read-only/editable state tested where applicable rather than inferred

### Fail criteria

- Website/readme claims disagree with tested build or category
- Source-only/screenshot/mock counted as shipped, unsupported capability silently omitted
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per product claim table, source SHA/package digest, actual action/blocked evidence, exact copy location.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
