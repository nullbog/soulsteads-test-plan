---
type: "Product Test Surface"
title: "Model Router"
description: "Soulsteads test plan concept: Model Router."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/model-router.md"
---

# Model Router

Alias, route eligibility, capacity, operator dashboard.



## PRODUCT-MODEL-ROUTER-ROUTER-01: Alias capability failure

**Related journey:** [ROUTER-01](../tests/ROUTER-01.md) (same user capability, independently scoped product check).

**User job:** Route Harness through model alias.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Model Router, Harness

**Role:** Router operator qualifying a tool-capable agent alias

**Severity:** P0

### Preconditions / fixtures

- Actual Model Router and compatible Harness at exact builds, two benign local deterministic fixture endpoints or supported configurable capability fixture; no paid provider credentials. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create text-only alias/route.
2. Send direct chat completion.
3. Run Harness tool-calling request.
4. Read error/log/dashboard.
5. Add tools capability and retry.

### Expected results

1. The saved alias advertises text capability and points to the intended fixture route.
2. A direct text chat completion returns the expected fixture response through that alias.
3. The tool-calling request is refused with an explicit capability mismatch before a tool can run.
4. The visible diagnostic identifies the selected alias or route and says that tools capability is missing.
5. The retry through the corrected route accepts the tool-capable request and returns the expected benign fixture result.

### Negative / recovery cases

- For ordinary documented capability mismatch verify visible actionable rejection rather than generic provider failure; adjust only approved fixture route/capability, verify actual tool-capable request result.

### Pass criteria

- Direct request succeeds.
- Tool failure names alias/route and missing tools capability.
- Retry succeeds after capability fix.

### Fail criteria

- Empty/generic provider error.
- Dashboard hides alias capabilities.
- Read-only label contradicts draft/apply behavior.

### Blocked criteria

- No supported local model with required capabilities, exact Router UI or compatible Harness; not claim tools worked from text-only fixture.

### Evidence

- Actual alias/route/status, redacted request/response markers, observed reason and corrected request result, exact fixture model/build.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Restore only disposable alias/routing config and stop local providers.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-MODEL-ROUTER-ROUTER-02: Credential separation

**Related journey:** [ROUTER-02](../tests/ROUTER-02.md) (same user capability, independently scoped product check).

**User job:** Operate Router without exposing inference access.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Model Router

**Role:** Dashboard owner and separately scoped inference caller

**Severity:** P0

### Preconditions / fixtures

- Actual isolated Router dashboard, version-appropriate owner enrollment, disposable documented dashboard and inference credential fixtures; no production keys. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Enroll first owner.
2. Save operator key.
3. Try inference key in dashboard.
4. Try dashboard credential for inference.
5. Reload/sign out/mobile.

### Expected results

1. Owner enrollment completes through the supported first-run path and the dashboard identifies the owner role.
2. Operator-key creation shows the intended scope and the documented storage or recovery guidance, with the secret excluded from evidence.
3. The inference key is refused by dashboard sign-in with a usable explanation of the expected credential.
4. Inference rejects the dashboard credential and returns a credential-scope error without running the request.
5. Reload and sign-out follow the documented lifetime, and the compact viewport keeps sign-in and recovery reachable.

### Negative / recovery cases

- Use normal product sign-in and supported inference test operations with mismatched fixture credential types as ordinary role validation; expect explicit refusal without mutation, recover via appropriate documented sign-in.

### Pass criteria

- Credentials rejected in wrong surface with clear copy.
- Recovery/reset path documented in UI.

### Fail criteria

- One credential silently works everywhere.
- Generated key loss has no recovery guidance.

### Blocked criteria

- Owner setup or separate inference fixture unavailable; source-only auth capability separately marked, no unsupported reset claim.

### Evidence

- Blank auth form and redacted wrong-role status, successful authorized dashboard and inference marker separately, logout/mobile observations; no credential values.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out and remove only disposable fixture credentials after review with owner authorization.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
