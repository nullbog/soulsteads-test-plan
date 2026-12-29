---
type: "Soulsteads Test Case"
title: "ADMIN-01: Team deployment guide"
description: "Executable Soulsteads test case ADMIN-01."
tags: ["soulsteads", "test-case", "16-admin-lifecycle", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ADMIN-01"
x-soulsteads-source: "journeys/16-admin-lifecycle.md"
x-soulsteads-phase: "16-admin-lifecycle"
x-soulsteads-order: 79
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager", "Website and selected deployment"]
x-soulsteads-role: "New deployment operator and second team member"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ADMIN-01: Team deployment guide

Source: [journeys/16-admin-lifecycle.md](../journeys/16-admin-lifecycle.md)

**User job:** Deploy for a small team safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Website and selected deployment

**Role:** New deployment operator and second team member

**Severity:** P0

### Preconditions / fixtures

- Clean supported disposable host or user account plus second authorized test user/agent; documented release-first deployment route, loopback or approved private TLS path only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Read actual release docs first and record platform, dependency, auth and shared-team limitations.
2. Install with approved supported path and verify executable/service identity and first console operation.
3. Keep default loopback or use documented approved private route; separately verify actual access and normal product sign-in from second test device if offered.
4. Invite/register second test identity using documented scoped role, or explicitly record single-operator limitation.
5. Complete one harmless shared issue/review or supported single-user control and record actual role boundaries and recovery instructions.

### Expected results

1. The guide identifies a supported platform, required services, sign-in method and limits on adding users for this exact release.
2. The installed executable matches the selected release. The owning service responds and the operator completes the first documented console action.
3. The permitted origin prompts for the intended sign-in. A second device qualifies only after it opens the approved route and completes that sign-in.
4. The invited user receives the specified role and no extra controls. A single-owner product has an explicit limitation in the deployment notes.
5. The job history attributes the action to the correct user. The guide identifies who can recover access and what state must be saved.

### Negative / recovery cases

- Omit one documented prerequisite in an empty fixture. Setup identifies that dependency and can resume once it is available without duplicate registrations.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Deployment guide produces expected installed build and usable app
- Private/local access and product auth are distinguished, no unsupported sharing claim
- Second identity completes actual supported role or documented product limitation

### Fail criteria

- Install/service result assumed from command exit only
- Team-ready claim unsupported by actual roles, broad credential sharing, or unsafe exposure
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact public paths, release receipts, local/private access result, identity roles and real harmless task evidence.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
