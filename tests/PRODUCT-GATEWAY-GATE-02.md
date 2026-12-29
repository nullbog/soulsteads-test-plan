---
type: "Soulsteads Test Case"
title: "PRODUCT-GATEWAY-GATE-02: Exact approval"
description: "Executable Soulsteads test case PRODUCT-GATEWAY-GATE-02."
tags: ["soulsteads", "test-case", "gateway", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-GATEWAY-GATE-02"
x-soulsteads-source: "products/gateway.md"
x-soulsteads-phase: "gateway"
x-soulsteads-order: 190
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-GATEWAY-GATE-01"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Gateway"]
x-soulsteads-role: "Authorized operator reviewing the exact pending mock request"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-GATEWAY-GATE-02: Exact approval

Source: [products/gateway.md](../products/gateway.md)

Depends on: [PRODUCT-GATEWAY-GATE-01](PRODUCT-GATEWAY-GATE-01.md)

**Related journey:** [GATE-02](../tests/GATE-02.md) (same user capability, independently scoped product check).

**User job:** Approve one external action safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Gateway

**Role:** Authorized operator reviewing the exact pending mock request

**Severity:** P0

### Preconditions / fixtures

- Dedicated isolated Gateway and harmless local stub with two separately labelled test requests, documented ordinary decision workflow and explicit approval for only the declared local effect. No network/provider access beyond the isolated fixture. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create two separate harmless requests through supported dedicated local fixture workflows.
2. Open actual approval queue and distinguish the two exact request IDs and their local scope.
3. Inspect one precise action preview including role/target/consequence and cancel; observe no fixture effect.
4. After explicit consent approve the selected exact benign request once; verify one matching local receipt.
5. Check ordinary completed/expired or duplicate-receipt fixture states using predesigned documented fixtures; no modified or replayed authorization requests.
6. Compare audit/status and the separate unresolved control request.

### Expected results

1. Two harmless local requests enter the pending fixture queue with different request IDs.
2. Each queue entry identifies its own request, creation time, destination and expiry in the visible scope.
3. The selected preview explains the role, target and consequence. Cancel returns to the unresolved request with no local receipt.
4. The explicit approval yields one receipt matched to the selected request ID, target and action.
5. The documented completed, expired or duplicate-receipt fixtures expose the correct existing status without another fixture receipt.
6. Audit and status agree on which request was resolved, and the separate control request remains visibly unresolved.

### Negative / recovery cases

- Use the normal fixture approval UI to inspect/cancel/approve it. For repeated or changed-request behavior, rely on a predesigned local acceptance fixture and its published contract; observe ordinary status and expected inert receipt count, not custom request crafting or bypass attempts. Stop after denial, error, or unknown outcome.

### Pass criteria

- Rows show short ID, created time, request ID, destination, expiry.
- Cancel says nothing approved.
- Queue/audit update or stale state is badged.
- Exact resubmit consumes approval; altered resubmit rejected.

### Fail criteria

- Identical approval rows.
- Native confirmation cancel silent.
- Manual refresh required with no stale indicator.

### Blocked criteria

- No local mock fixture, no documented decision workflow, no exact target/effect or consent, or fixture cannot guarantee no external side effects.

### Evidence

- Redacted approval rows, request labels, timestamps/expiry, visible cancel/approve statuses, local harmless outcome/receipt count and exact audit state.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Cancel any unresolved test item and stop fixture after preserving sanitized evidence; no actual external operation, token reuse outside fixture or broader permission.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
