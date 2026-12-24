---
type: "Soulsteads Test Case"
title: "PRODUCT-GATEWAY-GATE-02: Exact approval"
description: "Executable Soulsteads test case PRODUCT-GATEWAY-GATE-02."
tags: ["soulsteads", "test-case", "gateway", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-GATEWAY-GATE-02"
x-soulsteads-source: "products/gateway.md"
x-soulsteads-phase: "gateway"
x-soulsteads-order: 190
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-GATEWAY-GATE-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-GATEWAY-GATE-02: Exact approval

Source: [products/gateway.md](../products/gateway.md)

Depends on: [PRODUCT-GATEWAY-GATE-01](PRODUCT-GATEWAY-GATE-01.md)

**Related journey:** [GATE-02](../tests/GATE-02.md) (same user capability, independently scoped product check).

**User job:** Approve one external action safely.

### Steps

1. Call approval-required route twice.
2. Open approval queue.
3. Distinguish two requests.
4. Inspect exact preview.
5. Cancel confirmation.
6. Approve once.
7. Resubmit exact request.
8. Resubmit altered request.

### Pass criteria

- Rows show short ID, created time, request ID, destination, expiry.
- Cancel says nothing approved.
- Queue/audit update or stale state is badged.
- Exact resubmit consumes approval; altered resubmit rejected.

### Fail criteria

- Identical approval rows.
- Native confirmation cancel silent.
- Manual refresh required with no stale indicator.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
