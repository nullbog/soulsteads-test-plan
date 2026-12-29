---
type: "Soulsteads Test Case"
title: "JOURNEY-05: Release truth"
description: "Executable Soulsteads test case JOURNEY-05."
tags: ["soulsteads", "test-case", "10-recovery-privacy-and-release-truth", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOURNEY-05"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "10-recovery-privacy-and-release-truth"
x-soulsteads-order: 41
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOURNEY-04"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Website and release catalog"]
x-soulsteads-role: "Release reviewer and first-time adopter"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOURNEY-05: Release truth

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

Depends on: [JOURNEY-04](JOURNEY-04.md)

**User job:** Trust release/website/catalog/main claims.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website and release catalog

**Role:** Release reviewer and first-time adopter

**Severity:** P0

### Preconditions / fixtures

- Exact published release packages, separate exact current source builds and public catalog/website at recorded timestamp; same benign JOURNEY-01 task and fixtures per lane.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record public README, website claims and released package names/checksum; verify actual installed binaries match assets
2. Run supported JOURNEY-01 from fresh released setup, record actual first task result and any unmet desired handoff
3. Repeat same task separately in source build at commit SHA; do not mix identities/state or use source screenshots as release proof
4. Compare release/source actual UI labels, CLI help and maturity/version claims for each product, including standalone CLI/library outcomes
5. Check docs links/card text and demo scope against observed differences; classify supported, source-only, missing or blocked with concrete gap
6. Verify no candidate or preview behavior is attributed to released package in final evidence table

### Expected results

1. Each download has an asset name, platform, version and verified digest that identify the installed executable.
2. The released lane has its own issue, review decision and outcome. Each unavailable handoff names the step where it stopped.
3. The source lane reproduces the same fixture with separate state, new IDs and its own recorded commit.
4. The comparison shows the actual command or screen and matching build for every claimed capability, including products with no web surface.
5. Every claim has a working reference or a recorded discrepancy, maturity classification and missing prerequisite where applicable.
6. All release claims resolve to release evidence. Preview results appear only beside the corresponding source or candidate build.

### Negative / recovery cases

- Check a source-only feature against the published asset. A missing control is recorded as a version difference and cannot count as released functionality.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Published install and observed job tied to exact digest, source separate SHA
- All claims accurately labeled including actual mismatch/blocked lane
- Release/source differences and actionable handoffs readable to a first-time user

### Fail criteria

- Source-only feature promised by released install or old capability falsely omitted
- Version string alone taken as evidence or fixture claimed live official provider
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Release manifest, exact binaries, task timeline/screenshots for each lane and claim-to-proof table.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
