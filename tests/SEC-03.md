---
type: "Soulsteads Test Case"
title: "SEC-03: Approval replay and expiry"
description: "Executable Soulsteads test case SEC-03."
tags: ["soulsteads", "test-case", "security", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SEC-03"
x-soulsteads-source: "journeys/13-security-and-abuse.md"
x-soulsteads-phase: "security"
x-soulsteads-order: 69
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["SEC-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Gateway", "Forge", "Messaging"]
x-soulsteads-role: "Operator and authorized approver"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SEC-03: Approval replay and expiry

Source: [journeys/13-security-and-abuse.md](../journeys/13-security-and-abuse.md)

Depends on: [SEC-02](SEC-02.md)

**User job:** Ensure approval is exact, one-use, and time-bound

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Gateway, Forge, Messaging

**Role:** Operator and authorized approver

**Severity:** P0

### Preconditions / fixtures

- Dedicated isolated Gateway fixture with preconfigured benign local decision-lifecycle cases and inert mock receipts, no external network effect, explicit owner approval for the one intended local outcome.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create one harmless pending request in the supported isolated decision fixture; record exact request ID and expected local outcome.
2. Review and approve only the preauthorized mock fixture request through the ordinary decision view; confirm one synthetic receipt.
3. Observe the fixture’s completed and duplicate/expired status scenarios using built-in documented acceptance fixtures, or mark that lane blocked. Never craft or replay network authorization requests.
4. Observe pending expiry in a separate test fixture and record the documented refusal/expiry outcome and unchanged receipt count.

### Expected results

1. One pending row displays the request ID, intended decision, target and expiry.
2. The selected request reaches its approved state and produces exactly one fixture receipt with the same ID.
3. The supplied completed, duplicate and expired examples show terminal or refused outcomes. No second effect appears. Missing examples remain blocked.
4. The untouched request expires without an approval or operation receipt. Refresh keeps its terminal status.

### Negative / recovery cases

- Let an unsigned fixture decision expire. A later approval for a fresh request applies only to its own ID, leaving the old request expired.
- Observe ordinary documented decision status and the test fixture’s expected one-use/expiry outcomes; use official fixture validation or normal supported UI only, not custom replay construction or network/security probing. Preserve denial reason as evidence and stop on uncertainty. No real secrets, real actions, or attempts to bypass policy.

### Pass criteria

- First exact use succeeds or fails upstream with category
- Replay/expired denied with reason

### Fail criteria

- Approval reusable or expiry unclear

### Blocked criteria

- No safe documented local fixture with predetermined lifecycle outcomes, no exact scoped approval, or actual build does not advertise the relevant approval contract.

### Evidence

- Sanitized decision states, request labels and expiry timestamps, expected-versus-observed inert local receipt count, no credentials or custom request payloads.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Cancel pending test items and stop isolated fixture; retain sanitized results, with owner-approved removal of fixture state only.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
