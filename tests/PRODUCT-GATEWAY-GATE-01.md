---
type: "Soulsteads Test Case"
title: "PRODUCT-GATEWAY-GATE-01: First scoped key"
description: "Executable Soulsteads test case PRODUCT-GATEWAY-GATE-01."
tags: ["soulsteads", "test-case", "gateway", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-GATEWAY-GATE-01"
x-soulsteads-source: "products/gateway.md"
x-soulsteads-phase: "gateway"
x-soulsteads-order: 189
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Gateway"]
x-soulsteads-role: "Gateway owner issuing a scoped worker key"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-GATEWAY-GATE-01: First scoped key

Source: [products/gateway.md](../products/gateway.md)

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
