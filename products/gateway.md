---
type: "Product Test Surface"
title: "Agent Gateway"
description: "Soulsteads test plan concept: Agent Gateway."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/gateway.md"
---

# Agent Gateway

Scoped external operations, approvals, audit.



## PRODUCT-GATEWAY-GATE-01: First scoped key

**Related journey:** [GATE-01](../tests/GATE-01.md) (same user capability, independently scoped product check).

**User job:** Let worker check external service without provider key.

### Steps

1. Start Gateway with missing bootstrap key.
2. Create bootstrap key and owner account.
3. Inspect policy dashboard.
4. Issue worker key for automatic and approval routes.

### Pass criteria

- Missing bootstrap error names file/env.
- Dashboard shows workloads, operations, destinations, coverage.
- Key shown once, lifetime/revoke clear.

### Fail criteria

- Bare OS error.
- Default workload hides approval assignment without cue.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-GATEWAY-GATE-02: Exact approval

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

## PRODUCT-GATEWAY-GATE-03: Deny, expiry, revoke, upstream failure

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
