---
type: "Soulsteads Test Case"
title: "PRODUCT-MODEL-ROUTER-ROUTER-01: Alias capability failure"
description: "Executable Soulsteads test case PRODUCT-MODEL-ROUTER-ROUTER-01."
tags: ["soulsteads", "test-case", "model-router", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MODEL-ROUTER-ROUTER-01"
x-soulsteads-source: "products/model-router.md"
x-soulsteads-phase: "model-router"
x-soulsteads-order: 203
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MODEL-ROUTER-ROUTER-01: Alias capability failure

Source: [products/model-router.md](../products/model-router.md)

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
