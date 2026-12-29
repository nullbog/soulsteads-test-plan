---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-04: Service install success"
description: "Executable Soulsteads test case MGR-ONBOARD-04."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-04"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 104
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-ONBOARD-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Host owner and first console operator"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-04: Service install success

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-03](MGR-ONBOARD-03.md)

**User job:** Install and start private console

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Host owner and first console operator

**Severity:** P0

### Preconditions / fixtures

- Fresh ordinary test user on supported release platform, no installed Manager, approved public script and release digests.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Copy exact official curl service command after reviewing script and expected outcome
2. Run on clean fixture and capture elapsed time plus visible success receipt; absent receipt is not success even if pipeline returns zero
3. Verify installed executable and running service path/digest against release, state and printed local URL
4. Open printed URL on actual browser and complete the version-appropriate access-key or owner sign-in
5. Open Machines and verify local/console. Restart test service through documented owner path and check original state


### Expected results

1. The copied command identifies the intended official service installation.
2. The fixture reports a visible success receipt and elapsed time; an absent receipt remains unverified.
3. Executable path and digest, service, state and URL match the selected release.
4. The printed local URL opens the actual console and accepts the supported first sign-in.
5. Machines shows the local console; restarting preserves the original state.

### Negative / recovery cases

- Interrupt the disposable installation before the success receipt; do not count a zero pipeline status as installation, and inspect any reported partial state.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Exact public release installed without checkout, compiled source or sudo
- Actual console ready and correct first sign-in; local/console visible, no invented enrolled agents
- Restart preserves state and exposes clear next steps

### Fail criteria

- Wrong release, empty/failed stream counted successful, service not running or credential unavailable, duplicate state
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Redacted command output, installed/running path/digest, blank auth and local-console screenshots, elapsed time.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
