---
type: "Soulsteads Test Case"
title: "PRODUCT-MODEL-ROUTER-ROUTER-02: Credential separation"
description: "Executable Soulsteads test case PRODUCT-MODEL-ROUTER-ROUTER-02."
tags: ["soulsteads", "test-case", "model-router", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MODEL-ROUTER-ROUTER-02"
x-soulsteads-source: "products/model-router.md"
x-soulsteads-phase: "model-router"
x-soulsteads-order: 204
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-MODEL-ROUTER-ROUTER-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MODEL-ROUTER-ROUTER-02: Credential separation

Source: [products/model-router.md](../products/model-router.md)

Depends on: [PRODUCT-MODEL-ROUTER-ROUTER-01](PRODUCT-MODEL-ROUTER-ROUTER-01.md)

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
