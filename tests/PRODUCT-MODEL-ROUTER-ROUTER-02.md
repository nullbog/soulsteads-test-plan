---
type: "Soulsteads Test Case"
title: "PRODUCT-MODEL-ROUTER-ROUTER-02: Credential separation"
description: "Executable Soulsteads test case PRODUCT-MODEL-ROUTER-ROUTER-02."
tags: ["soulsteads", "test-case", "model-router", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MODEL-ROUTER-ROUTER-02"
x-soulsteads-source: "products/model-router.md"
x-soulsteads-phase: "model-router"
x-soulsteads-order: 204
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-MODEL-ROUTER-ROUTER-01"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Model Router"]
x-soulsteads-role: "Dashboard owner and separately scoped inference caller"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MODEL-ROUTER-ROUTER-02: Credential separation

Source: [products/model-router.md](../products/model-router.md)

Depends on: [PRODUCT-MODEL-ROUTER-ROUTER-01](PRODUCT-MODEL-ROUTER-ROUTER-01.md)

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
