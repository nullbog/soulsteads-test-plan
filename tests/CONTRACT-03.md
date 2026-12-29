---
type: "Soulsteads Test Case"
title: "CONTRACT-03: Gateway policy contract"
description: "Executable Soulsteads test case CONTRACT-03."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-03"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 158
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CONTRACT-02"]
x-soulsteads-evidence: ["api-response", "log", "observed-result"]
x-soulsteads-products: ["Gateway"]
x-soulsteads-role: "Fixture owner reviewing a mock approval and scoped worker issuing it"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-03: Gateway policy contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-02](CONTRACT-02.md)

**User job:** Approve exact actions

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Gateway

**Role:** Fixture owner reviewing a mock approval and scoped worker issuing it

**Severity:** P0

### Preconditions / fixtures

- Actual Gateway with dedicated local mock action fixture, documented test role and explicit owner decision boundary; no real external action or security testing.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open supported workload configuration and confirm displayed local fixture target, purpose and owner-approved scope.
2. Create a benign fixture request through ordinary documented means; review its exact request identity, local target and pending approval state.
3. Decline one mock request and verify no fixture effect, with denial recorded in the supported audit view.
4. For separate preapproved harmless mock request, approve its exact visible action and observe one local receipt and corresponding audit record.
5. Inspect normal documented completed/expired request UI or status after the fixture run and confirm it is not still pending; no security probing.

### Expected results

1. The workload view identifies the approved local target, purpose and exact scope for the fixture.
2. The created request has a visible stable ID, the declared local target and a pending approval state.
3. The denied request shows an audit decision with no local effect receipt for that ID.
4. The explicitly approved request produces one matching local receipt, and the audit records its exact action and decision.
5. The supported status view reflects each fixture's terminal state and clears it from pending approvals.

### Negative / recovery cases

- Decline a benign fixture request in the queue, then refresh its normal status view. It remains denied with an audit decision and has no mock receipt, while a separate approved fixture keeps its own receipt.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Review identifies the exact authorized mock request, its target and decision.
- Decline yields no effect; approved fixture yields one matching receipt.
- Completed, denied or expired status and audit correspond to observed outcomes.

### Fail criteria

- Approval target or decision is ambiguous, or receipt does not match declared action.
- Unapproved mock effect, unexpected duplicate or completed request shown as pending.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Fixture configuration label, redacted request/decision IDs, local receipt count, actual audit/expiry status.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
