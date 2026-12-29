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

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Gateway

**Role:** Gateway owner issuing a scoped worker key

**Severity:** P0

### Preconditions / fixtures

- Dedicated disposable Gateway state and a harmless local stub, no external provider, production data or real credentials; exact build and documented initial enrollment, policy and temporary worker setup. Worker scope intentionally limited to the fixture. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Start Gateway with missing bootstrap key.
2. Create bootstrap key and owner account.
3. Inspect policy dashboard.
4. Issue worker key for automatic and approval routes.

### Expected results

1. Startup refuses the missing-bootstrap fixture and identifies the relevant file or environment variable.
2. After authorized bootstrap and owner creation, the owner can sign in and see the administration surface.
3. The policy dashboard lists the fixture workloads, allowed operations, destinations and their approval coverage.
4. The worker key shows the two intended route scopes, expiry and revocation guidance. Its value is displayed only at issuance and kept out of evidence.

### Negative / recovery cases

- The setup-negative lane is a fresh temporary install with missing required bootstrap/enrollment prerequisite; read its normal diagnostic, then use the documented owner setup. Do not create or advertise a broader scope in order to get the local fixture to work.

### Pass criteria

- Missing bootstrap error names file/env.
- Dashboard shows workloads, operations, destinations, coverage.
- Key shown once, lifetime/revoke clear.

### Fail criteria

- Bare OS error.
- Default workload hides approval assignment without cue.

### Blocked criteria

- No supported isolated Gateway runtime, local stub, documented enrollment path, verified role scope or explicit approval for temporary credential issuance; unsupported package behavior recorded separately.

### Evidence

- Blank auth/setup UI, sanitized setup diagnostic, visible policy/workload coverage, one-time/masked credential labels and revoke/lifetime guidance; no actual credential values.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Revoke only the test key with explicit owner consent and stop the dedicated local instance; retain sanitized receipts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-GATEWAY-GATE-02: Exact approval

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

## PRODUCT-GATEWAY-GATE-03: Deny, expiry, revoke, upstream failure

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
