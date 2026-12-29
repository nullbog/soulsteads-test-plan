---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-08: Register Workboard"
description: "Executable Soulsteads test case MGR-ONBOARD-08."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-08"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 108
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-ONBOARD-07"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager", "Workboard"]
x-soulsteads-role: "Manager owner and Workboard owner"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-08: Register Workboard

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-07](MGR-ONBOARD-07.md)

**User job:** Connect first shared board

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager, Workboard

**Role:** Manager owner and Workboard owner

**Severity:** P0

### Preconditions / fixtures

- Actual Workboard on local fixture with dedicated test data and version-correct Manager build; known app URL and service state.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. In Setup select existing local machine and Workboard component type; inspect prefilled labels and address fields
2. Enter supported fixture service details and preview generated policy; validate, cancel once and confirm no change
3. Approve fixture-only registration and refresh or restart as documented
4. Compare registered Workboard resource, Apps and Services with actual running Workboard identity
5. Launch native app, complete normal sign-in and create a harmless issue; read it back after refresh


### Expected results

1. The selected machine, Workboard type and address fields identify the intended fixture.
2. The preview contains valid intended policy; cancel leaves the original inventory unchanged.
3. Only the approved fixture registration is present after the documented refresh or restart.
4. Manager’s resource and app records match the actual Workboard identity and service.
5. The native app requires its normal sign-in and the harmless issue remains after refresh.

### Negative / recovery cases

- Cancel the Workboard registration preview; no new Manager resource appears, and an approved retry names the same intended service.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Generated policy validates with exact supported kind, host and normalized URL
- Manager registration points to actual native app and explicit sign-in method
- Real issue proves first use rather than mere service port reachability

### Fail criteria

- Generated config rejected, wrong defaults or target, ambiguous sign-in, green without actual Workboard operation
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Setup preview/validation/cancel, exact app resource, Workboard sign-in and first issue ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
