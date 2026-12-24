---
type: "Soulsteads Test Case"
title: "PRODUCT-GATEWAY-GATE-03: Deny, expiry, revoke, upstream failure"
description: "Executable Soulsteads test case PRODUCT-GATEWAY-GATE-03."
tags: ["soulsteads", "test-case", "gateway", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-GATEWAY-GATE-03"
x-soulsteads-source: "products/gateway.md"
x-soulsteads-phase: "gateway"
x-soulsteads-order: 191
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-GATEWAY-GATE-02"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-GATEWAY-GATE-03: Deny, expiry, revoke, upstream failure

Source: [products/gateway.md](../products/gateway.md)

Depends on: [PRODUCT-GATEWAY-GATE-02](PRODUCT-GATEWAY-GATE-02.md)

**Related journey:** [GATE-03](../tests/GATE-03.md) (same user capability, independently scoped product check).

**User job:** Recover from unsafe or failed operation.

### Steps

1. Deny approval.
2. Let approval expire.
3. Revoke worker key.
4. Force DNS/connect/TLS/oversize upstream failure.
5. Inspect audit/log/UI.

### Pass criteria

- Deny/expire/revoke states explicit.
- Failure category is safe and specific: dns_disallowed, connect, tls,
  redirect, oversize, contract, adapter, plugin.

### Fail criteria

- Empty 502 with no category.
- Audit shows success/policy admit but not failure reason.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
