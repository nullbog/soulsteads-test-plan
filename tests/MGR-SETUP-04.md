---
type: "Soulsteads Test Case"
title: "MGR-SETUP-04: Configure policy automatically"
description: "Executable Soulsteads test case MGR-SETUP-04."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-04"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 116
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Policy owner on a disposable machine"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-04: Configure policy automatically

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-03](MGR-SETUP-03.md)

**User job:** Avoid hand-edit TOML/JSON

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Policy owner on a disposable machine

**Severity:** P0

### Preconditions / fixtures

- Disposable existing machine and component config; use supported job wizard and one benign intentionally invalid input.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Choose supported fixture recipe and record current inventory/policy identity
2. Inspect generated config preview for exact machine/component IDs, URLs and owner actions; validate before apply
3. Enter invalid form value, observe actionable validation and no partial durable change
4. Correct value; review diff and cancel once, confirm original config unchanged
5. Approve selected fixture-only change, revalidate and inspect actual app/service result separately


### Expected results

1. The chosen recipe and original inventory/policy identity are recorded.
2. The preview names the intended machine, component IDs, URLs and owner actions and validates.
3. Invalid input produces actionable feedback without a partial durable change.
4. The corrected diff is reviewable and cancel preserves the original configuration.
5. The approved change validates and matches the selected fixture; native service readiness is checked independently.

### Negative / recovery cases

- Enter an invalid fixture port or path; validation identifies the field and the original policy remains intact.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Every generated kind/path/URL accepted by documented schema
- Preview and apply are scoped; validation before change, cancel no-op
- Resulting resource exactly matches chosen fixture, process readiness not inferred from policy

### Fail criteria

- Rejected generated config, undocumented edit, silent apply, wrong target or misleading health
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Preview, validation feedback and diff, canceled/approved receipt, resultant config/resource redacted.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
