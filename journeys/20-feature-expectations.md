---
type: "Test Journey"
title: "Feature expectations"
description: "Soulsteads test plan concept: Feature expectations."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/20-feature-expectations.md"
---

# Feature expectations

## FEATURE-01: Expected feature truth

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

## FEATURE-02: Demo-to-real parity

**User job:** Reproduce demo job

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website and live product

**Role:** Prospective adopter following a demo

**Severity:** P1

### Preconditions / fixtures

- Exact real product demo/video or example, public released installer, fresh disposable supported host and same benign task data; approved local fixture operations only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Identify shown product/version, job, starting prerequisites and visible final result
2. Transcribe essential demo steps including any explicit CLI or native app handoff into observation checklist
3. Start fresh supported release install from documented route and verify asset/actual binary
4. Reproduce same task with harmless equivalent fixture in actual supported interface; record time, handoffs and failures independently
5. Compare final actual artifact/state with demo, distinguish source-only demo and unavailable dependencies
6. Repeat corresponding source lane if explicitly needed, label exact build and report actionable copy/setup discrepancy

### Expected results

1. The demo record specifies the product version if visible, starting conditions and the concrete result shown.
2. The checklist captures all required transitions, including off-screen setup and changes of application.
3. The clean installation receipt and running executable match the selected release asset.
4. The same job reaches the demonstrated result or stops at a precisely identified missing step with a reproducible observation.
5. The comparison distinguishes a release mismatch from missing fixture prerequisites and behavior demonstrated only in source.
6. The independent source result names its revision and identifies which guide, command or demo claim needs correction.

### Negative / recovery cases

- Repeat a populated demo action on an empty fixture. The first-use path explains how to create the prerequisite and never shows demo objects as live records.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Demo task reproducible for advertised build with documented prerequisites
- Manual relay, native sign-in, setup and first-use result measurable and disclosed
- Actual result/evidence matches demonstrated job or mismatch explicitly filed

### Fail criteria

- Demo hides manual step or implies feature in wrong version
- Installer or imported fixture mistaken for actual operation; screenshot-only claim
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Demo URL/time offsets, exact build, timed workflow screenshots and output IDs/digest, manual handoffs.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## FEATURE-03: Challenge regression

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
