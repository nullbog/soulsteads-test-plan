---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-12: Upgrade backup uninstall"
description: "Executable Soulsteads test case MGR-ONBOARD-12."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-12"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 112
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-ONBOARD-11"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner of a disposable upgrade and backup fixture"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-12: Upgrade backup uninstall

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-11](MGR-ONBOARD-11.md)

**User job:** Operate Manager lifecycle

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Owner of a disposable upgrade and backup fixture

**Severity:** P0

### Preconditions / fixtures

- Disposable prior-release Manager with a benign profile and local credential/state, documented supported upgrade/backup/remove paths; exact old/new release receipts.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create harmless profile and record ID, service unit and state manifest
2. Take documented backup, verify backup readable and original state stays intact
3. Upgrade fixture using supported approach; verify new binary path/digest and existing sign-in/profile, or record explicit refused upgrade
4. Restore backup into separate disposable state and verify old profile/credential boundary and service operation
5. Follow documented stop/disable/remove path after fixture consent; confirm service stopped and retained vs removed data clearly labeled


### Expected results

1. The fixture profile ID, unit and state manifest are recorded.
2. The backup is readable and the original state remains intact.
3. The upgrade either reports a supported refusal or yields the new binary digest with existing sign-in and profile.
4. The separate restored fixture recovers the expected profile and credential boundary.
5. The documented removal stops the service and identifies retained and removed fixture data.

### Negative / recovery cases

- Attempt an unsupported upgrade only on the fixture; refusal preserves the prior state and identifies the supported recovery route.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Backup and upgrade paths explicitly support selected version and state, actual new digest proven
- Restore on separate fixture recovers expected identity/records
- Removal obeys documented retention without silently deleting account or data

### Fail criteria

- Upgrade overwrites unapproved binary or loses profile/credential, invalid backup claimed restorable, removal ambiguous
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Old/new digest, backup verification, profile ID before/after/restore, service status and removal receipt.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
