---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-10: Software and Vault setup"
description: "Executable Soulsteads test case MGR-ONBOARD-10."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-10"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 110
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-ONBOARD-09"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager", "Vault"]
x-soulsteads-role: "Local package operator and fixture Vault owner"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-10: Software and Vault setup

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-09](MGR-ONBOARD-09.md)

**User job:** Install/browse software and store credentials safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager, Vault

**Role:** Local package operator and fixture Vault owner

**Severity:** P0

### Preconditions / fixtures

- Actual source Manager with supported Software staged archive fixture; public release legacy lane separately, dedicated test Vault account and dummy credential.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Software or version-appropriate Setup with one local machine; identify supported products and installer limits
2. Select a staged approved archive, inspect target, checksum, product/version and preview; cancel once
3. Approve fixture-only install, compare receipt path/digest with actual installed binary; do not yet call it running
4. Create disposable Vault only when app binding is needed; lock/unlock and bind explicit supported test resource without displaying secret
5. Launch supported app or follow clearly labeled manual native sign-in and verify a harmless operation


### Expected results

1. Software or Setup identifies supported products and applicable installer limits.
2. The staged archive preview names its target, version, checksum and path; cancel changes nothing.
3. The approved receipt matches the actual fixture binary path and digest without claiming it is running.
4. The disposable Vault locks and unlocks and binds only the selected supported resource without revealing its secret.
5. The native app launches through the supported binding or clearly requires manual sign-in, and the harmless operation succeeds.

### Negative / recovery cases

- Cancel a staged package preview and verify no installation receipt or binary change; locked Vault must not expose the dummy secret.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Catalog/install/state distinctions and supported platform clear
- Staged receipt matches actual package; no secret sharing and no automatic configuration claim
- Vault lock/binding and native first use distinct and verifiable

### Fail criteria

- Unqualified staged package marked ready, unsupported app assumed SSO, credential exposure or duplicate install
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Catalog and preview, exact receipt, blank Vault state, redacted binding, real native first-use result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
