---
type: "Soulsteads Test Case"
title: "PRODUCT-MODEL-ROUTER-ROUTER-01: Alias capability failure"
description: "Executable Soulsteads test case PRODUCT-MODEL-ROUTER-ROUTER-01."
tags: ["soulsteads", "test-case", "model-router", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MODEL-ROUTER-ROUTER-01"
x-soulsteads-source: "products/model-router.md"
x-soulsteads-phase: "model-router"
x-soulsteads-order: 203
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Model Router", "Harness"]
x-soulsteads-role: "Router operator qualifying a tool-capable agent alias"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MODEL-ROUTER-ROUTER-01: Alias capability failure

Source: [products/model-router.md](../products/model-router.md)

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
