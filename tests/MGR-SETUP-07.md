---
type: "Soulsteads Test Case"
title: "MGR-SETUP-07: Set up scoped actions"
description: "Executable Soulsteads test case MGR-SETUP-07."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-07"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 119
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-06"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager", "Gateway"]
x-soulsteads-role: "Policy owner and scoped fixture workload operator"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-07: Set up scoped actions

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-06](MGR-SETUP-06.md)

**User job:** Configure Gateway safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager, Gateway

**Role:** Policy owner and scoped fixture workload operator

**Severity:** P0

### Preconditions / fixtures

- Local benign mock service and approved fixture Gateway configuration, explicit owner and scoped test worker; no external writes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Select supported scoped-action recipe and inspect existing route/policy prerequisites
2. Open documented fixture configuration and scope preview; record target and benign effect before authorizing
3. Create test workload credential via supported owner flow, store privately and verify role label
4. Run one documented harmless permitted fixture operation and verify actual local response/receipt; inspect separate synthetic pending decision and deny/cancel once
5. After explicit consent approve a different fixture-only action, verify decision and expected outcome; remove test grant through supported workflow and inspect state


### Expected results

1. The recipe identifies the existing fixture route and policy prerequisites.
2. The preview names the exact target, scope and benign effect before approval.
3. The test workload credential is privately stored and has the intended role.
4. The permitted request returns its actual receipt; cancel or denial causes no fixture effect.
5. Only the separately approved fixture action has its expected result; grant removal is reflected in state.

### Negative / recovery cases

- Deny or cancel a synthetic pending action; its downstream fixture has no effect and the decision is recorded when supported.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Scope and exact local target clear, no automatic broad grant
- Actual benign receipt matches approved action; no effect from cancel/denial
- User understands decision, revoke outcome and source state

### Fail criteria

- Ambiguous target or permission, false success, effect without approval, secrets captured or integration claim unsupported
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Scoped preview, redacted role, fixture request/decision IDs, local receipts and removal status.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
