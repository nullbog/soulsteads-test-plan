---
type: "Soulsteads Test Case"
title: "PRODUCT-GATEWAY-GATE-03: Deny, expiry, revoke, upstream failure"
description: "Executable Soulsteads test case PRODUCT-GATEWAY-GATE-03."
tags: ["soulsteads", "test-case", "gateway", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-GATEWAY-GATE-03"
x-soulsteads-source: "products/gateway.md"
x-soulsteads-phase: "gateway"
x-soulsteads-order: 191
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-GATEWAY-GATE-02"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Gateway"]
x-soulsteads-role: "Owner operating the normal lifecycle of fixture requests and keys"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-GATEWAY-GATE-03: Deny, expiry, revoke, upstream failure

Source: [products/gateway.md](../products/gateway.md)

Depends on: [PRODUCT-GATEWAY-GATE-02](PRODUCT-GATEWAY-GATE-02.md)

**Related journey:** [GATE-03](../tests/GATE-03.md) (same user capability, independently scoped product check).

**User job:** Recover from unsafe or failed operation.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Gateway

**Role:** Owner operating the normal lifecycle of fixture requests and keys

**Severity:** P0

### Preconditions / fixtures

- Isolated supported Gateway with a local inert dependency and temporary authorized identity, separate preconfigured fixture cases for ordinary service unavailable and harmless deny/expiry/revocation lifecycle. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. In an isolated synthetic decision fixture deny one harmless request; verify no mock receipt.
2. Observe expiry on a documented fixture with expiry behavior, no crafted request.
3. Use documented owner offboarding for the fixture key after explicit approval; verify ordinary status.
4. Use predesigned harmless local dependency-unavailable acceptance fixtures for each supported failure category; do not probe real destinations.
5. Inspect actual audit/log/UI, restore fixture and verify an ordinary benign operation.

### Expected results

1. Denial is recorded for the selected request with no mock receipt.
2. The expiry fixture shows the documented terminal state and removes the request from active approvals.
3. The fixture key's lifecycle displays its revoked or disabled state after authorized offboarding.
4. Each dependency fixture reports the expected actionable failure category and has no successful operation receipt.
5. Logs, audit and visible status identify the failed fixture result. After restore, an ordinary benign operation returns the expected result with its own receipt.

### Negative / recovery cases

- Use only owner-approved documented UI lifecycle and a predesigned dependency fixture which reports labelled failure; do not generate network attack traffic, probe endpoints, customize denial mechanisms or weaken TLS. Read the observed category and restore only the test dependency via its supported control path; stop on unknown outcome.

### Pass criteria

- Deny/expire/revoke states explicit.
- Failure category is safe and specific: dns_disallowed, connect, tls,
  redirect, oversize, contract, adapter, plugin.

### Fail criteria

- Empty 502 with no category.
- Audit shows success/policy admit but not failure reason.

### Blocked criteria

- Fixture cannot be isolated, role consent absent, expected category not supported on selected build, or appropriate local mock failure mode does not exist. Do not substitute a live downstream system.

### Evidence

- Sanitized status/category and mock outcome, approval decision and temporary key status labels, timestamps, local restored health. No actual credential or private host information.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Cancel unresolved fixture decisions and revoke temporary fixture credential after explicit approval; restore/stop the dedicated test instance.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
