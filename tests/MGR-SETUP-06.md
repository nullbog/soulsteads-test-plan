---
type: "Soulsteads Test Case"
title: "MGR-SETUP-06: Connect team board"
description: "Executable Soulsteads test case MGR-SETUP-06."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-06"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 118
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-05"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager", "Workboard"]
x-soulsteads-role: "Manager owner, fixture worker and independent reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-06: Connect team board

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-05](MGR-SETUP-05.md)

**User job:** Set up Workboard identities/job

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager, Workboard

**Role:** Manager owner, fixture worker and independent reviewer

**Severity:** P0

### Preconditions / fixtures

- Local actual Workboard fixture, supported Manager registration, owner/worker/independent reviewer and one benign checklist task.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. From selected team-board recipe identify Workboard dependency, installation and configuration status separately
2. Install or register only via supported path, inspect preview and approved exact resource
3. Open native Workboard with correct owner login; create project/issue with criteria and explicit role guides
4. Assign/claim using supported worker path, submit real harmless evidence, reviewer independently reviews and completes documented state
5. Reload Manager and Workboard, compare linked real issue and actual state; count manual operator handoffs


### Expected results

1. The recipe distinguishes Workboard dependency, installation and configuration status.
2. The supported preview and approval name the exact fixture resource.
3. Native owner sign-in succeeds and the issue records its criteria and roles.
4. The worker’s evidence and independent review produce the documented issue state.
5. Reloaded native state and any Manager link agree; manual handoffs are counted.

### Negative / recovery cases

- Attempt an issue transition without its required evidence or role; the issue remains in its prior state until the correct fixture action succeeds.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- First board ready via visible steps and correct native login
- Separate worker/reviewer roles and durable issue/evidence complete
- Manager accurately references app without claiming universal task state

### Fail criteria

- Package receipt treated board ready, wrong role/key, issue unreviewed marked Done or source-only integration claimed
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Recipe checklist, register and native app receipt, issue/evidence/reviewer IDs, manual bridges.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
