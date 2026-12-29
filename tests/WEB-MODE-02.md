---
type: "Soulsteads Test Case"
title: "WEB-MODE-02: API-only authorization and retained data"
description: "Executable Soulsteads test case WEB-MODE-02."
tags: ["soulsteads", "test-case", "32-web-ui-controls", "journey"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "WEB-MODE-02"
x-soulsteads-source: "journeys/32-web-ui-controls.md"
x-soulsteads-phase: "32-web-ui-controls"
x-soulsteads-order: 262
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Workboard", "Skillstore", "Forge", "Gateway", "Model Router"]
x-soulsteads-role: "Fixture operator and separately scoped authorized API client; an anonymous or invalid client is the negative control."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "docker", "podman"], "required_receipts": ["authorized-api", "anonymous-control", "durable-state", "private-product-state"], "required_roles": ["operator", "api-client"], "required_build_keys": [], "variant_build": true}
x-soulsteads-variants: ["workboard", "skillstore", "skillstore-python", "forge", "gateway", "router"]
---

# WEB-MODE-02: API-only authorization and retained data

Source: [journeys/32-web-ui-controls.md](../journeys/32-web-ui-controls.md)

**User job:** Keep using a protected product API after its browser UI has been turned off.

**Products:** Workboard, Skillstore, Forge, Gateway, Model Router

**Role:** Fixture operator and separately scoped authorized API client; an anonymous or invalid client is the negative control.

**Human gate:** false

**Automation class:** journey

**Severity:** P0

**Variants:** workboard, skillstore, skillstore-python, forge, gateway, router

### Preconditions / fixtures

- A fresh, isolated instance with UI disabled, one preexisting harmless fixture record and separate authorized and invalid credentials. Use the product's actual API and permissions: Workboard board/schema, Skillstore registry RPC, Forge operation, Gateway admin or workload API, and Router status or inference API.
- No external target, real agent data or broad credential is required. For a Router inference check use a controlled deterministic fixture backend; unavailable upstream is not a successful inference.

### Steps

1. Start the service with the documented opt-out and check the actual UI page and asset paths from the same approved local network boundary.
2. Call a protected API with no credential and an invalid fixture credential. Record status and sanitized error without retrying with elevated access.
3. Call the same supported operation with its correctly scoped test credential, and read the seeded object or product status. For private-read Skillstore, confirm that mode was explicitly selected.
4. Attempt a harmless operation outside that credential's documented scope or a revoked fixture credential, using only an ordinary supported request.
5. Restart the service with the same state and repeat the authorized read; then re-enable the UI and inspect the same object or state in its native view where supported.
6. Compare actual responses, authentication boundaries and retained fixture identity across both modes; identify any API or browser capability not supported by the selected build.

### Expected results

1. UI documents/assets are unavailable while the intended listener or service stays up under the documented mode.
2. Missing and invalid credentials are rejected according to that API's actual contract and do not expose private data.
3. The scoped credential obtains the intended API result and the seeded fixture or status is identifiable.
4. The unauthorized scope or revoked credential is refused without a fixture mutation.
5. Restart retains the same source state, and the re-enabled native UI shows that state where the product supports it.
6. Observed API and UI state agree without implying an unsupported browser feature or a successful model response from health alone.

### Negative / recovery cases

- Incorrect key, revoked credential, unavailable fixture backend and invalid environment value are separate negative lanes. Restore only the disposable configuration and repeat with the scoped credential.
- Gateway OAuth callbacks and product API routes may remain available by design; do not treat their existence alone as a browser dashboard.

### Pass criteria

- UI suppression, unauthenticated denial, authorized use, scope enforcement and state retention are verified for every applicable variant.

### Fail criteria

- A disabled page remains served, an unauthorized client reads or mutates protected data, or the service loses the fixture on an ordinary restart.

### Blocked criteria

- Scoped fixture credentials, supported API operation or required isolated dependency cannot be provisioned.

### Evidence

- Sanitized request paths, statuses, source record IDs, scope and build identity; never retain authorization headers or response secrets.

### Cleanup

- Revoke disposable credentials if the product supports it, then stop and dispose of the test instance and state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
