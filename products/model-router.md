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

### Steps

1. Create text-only alias/route.
2. Send direct chat completion.
3. Run Harness tool-calling request.
4. Read error/log/dashboard.
5. Add tools capability and retry.

### Pass criteria

- Direct request succeeds.
- Tool failure names alias/route and missing tools capability.
- Retry succeeds after capability fix.

### Fail criteria

- Empty/generic provider error.
- Dashboard hides alias capabilities.
- Read-only label contradicts draft/apply behavior.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-MODEL-ROUTER-ROUTER-02: Credential separation

**Related journey:** [ROUTER-02](../tests/ROUTER-02.md) (same user capability, independently scoped product check).

**User job:** Operate Router without exposing inference access.

### Steps

1. Enroll first owner.
2. Save operator key.
3. Try inference key in dashboard.
4. Try dashboard credential for inference.
5. Reload/sign out/mobile.

### Pass criteria

- Credentials rejected in wrong surface with clear copy.
- Recovery/reset path documented in UI.

### Fail criteria

- One credential silently works everywhere.
- Generated key loss has no recovery guidance.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
