---
type: "Soulsteads Test Case"
title: "ONBOARD-02: Platform fit before install"
description: "Executable Soulsteads test case ONBOARD-02."
tags: ["soulsteads", "test-case", "17-install-and-onboarding", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ONBOARD-02"
x-soulsteads-source: "journeys/17-install-and-onboarding.md"
x-soulsteads-phase: "17-install-and-onboarding"
x-soulsteads-order: 84
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["ONBOARD-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Website and selected product installer"]
x-soulsteads-role: "Prospective operator on a supported and an unsupported platform"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ONBOARD-02: Platform fit before install

Source: [journeys/17-install-and-onboarding.md](../journeys/17-install-and-onboarding.md)

Depends on: [ONBOARD-01](ONBOARD-01.md)

**User job:** Avoid late exclusion

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website and selected product installer

**Role:** Prospective operator on a supported and an unsupported platform

**Severity:** P1

### Preconditions / fixtures

- Actual public install docs and clean supported/unsupported test environments by advertised platform; record exact build and dependencies.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. List each product advertised OS/architecture and prerequisite before executing commands
2. Map chosen host to compatible glibc/user session/engine/database/model requirements; note source vs binary
3. Follow eligible product preflight and observe accepted or rejected reason
4. Use isolated unsupported fixture or documentation review if no host exists; confirm no install attempt counted as success
5. On corrected supported fixture verify actual receipt and user first-operation prerequisite

### Expected results

1. Each listed product has an explicit OS, architecture, runtime dependency and installation route or a recorded omission.
2. The host comparison names every unmet prerequisite and distinguishes a usable binary from a source-only build.
3. The preflight accepts the matching fixture or names the specific unsupported platform or missing dependency.
4. The unsupported case has no success receipt or misleading install claim. A documentation-only observation stays separate from a live rejection.
5. The corrected fixture produces the documented receipt and the required service, model or first-use command is identifiable.

### Negative / recovery cases

- Use the documented unsupported fixture platform. The user can identify the limitation and an available alternative before any host changes.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Platform/dependency constraints up front and precise
- Unsupported route refuses or clearly labels limitation without mutation
- Supported route reaches actual next step; missing host blocked per platform

### Fail criteria

- Prerequisite buried or only discovered after partial install, unsupported environment falsely pass
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-product platform matrix, exact docs/release, preflight/receipt/error and support gaps.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
