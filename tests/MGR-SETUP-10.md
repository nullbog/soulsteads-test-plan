---
type: "Soulsteads Test Case"
title: "MGR-SETUP-10: Pause resume repair"
description: "Executable Soulsteads test case MGR-SETUP-10."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-10"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 122
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-09"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner resuming a disposable setup"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-10: Pause resume repair

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-09](MGR-SETUP-09.md)

**User job:** Recover setup interruptions

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Owner resuming a disposable setup

**Severity:** P1

### Preconditions / fixtures

- Setup wizard fixture with one validated preview, one staged package receipt and one known failing local service.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Begin supported wizard and record selected recipe, host and completed prerequisite checks
2. Pause at preview before approval or close browser; reload and observe documented draft/recovery behavior
3. Complete an approved fixture-only staged action, simulate ordinary interruption before next setup step
4. Resume using displayed status; verify receipt already completed and no duplicate mutation
5. Fix known fixture path/port/config using documented route and validate; independently verify native app responds


### Expected results

1. The selected recipe, host and completed checks are recorded.
2. Reload shows the documented draft or recovery behavior at the unapproved preview.
3. The approved action produces its receipt before the simulated interruption.
4. Resume recognizes the completed receipt and does not repeat the mutation.
5. The documented repair validates and the native app independently responds.

### Negative / recovery cases

- Interrupt after one approved receipt; resuming identifies the completed action and does not apply it twice.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Interrupted setup exposes exact completed/pending/failed step and safe next action
- Resume preserves identity and never repeats completed mutation without reason
- Repair restores actual usability and no stale ready state

### Fail criteria

- Lost wizard/draft without warning, duplicate install, obscure failure or false ready after repair
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Before/paused/resumed status, exact receipt count, repair proof and native response.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
