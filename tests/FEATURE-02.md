---
type: "Soulsteads Test Case"
title: "FEATURE-02: Demo-to-real parity"
description: "Executable Soulsteads test case FEATURE-02."
tags: ["soulsteads", "test-case", "20-feature-expectations", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "FEATURE-02"
x-soulsteads-source: "journeys/20-feature-expectations.md"
x-soulsteads-phase: "20-feature-expectations"
x-soulsteads-order: 99
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["FEATURE-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Website and live product"]
x-soulsteads-role: "Prospective adopter following a demo"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# FEATURE-02: Demo-to-real parity

Source: [journeys/20-feature-expectations.md](../journeys/20-feature-expectations.md)

Depends on: [FEATURE-01](FEATURE-01.md)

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
