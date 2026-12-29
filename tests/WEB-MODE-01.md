---
type: "Soulsteads Test Case"
title: "WEB-MODE-01: Default, opt-out and re-enable"
description: "Executable Soulsteads test case WEB-MODE-01."
tags: ["soulsteads", "test-case", "32-web-ui-controls", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "WEB-MODE-01"
x-soulsteads-source: "journeys/32-web-ui-controls.md"
x-soulsteads-phase: "32-web-ui-controls"
x-soulsteads-order: 258
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Workboard", "Skillstore", "Forge", "Gateway", "Model Router"]
x-soulsteads-role: "Local fixture operator with product-specific credentials and authority to restart the disposable service."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "docker", "podman"], "required_receipts": ["native-auth", "browser-controls", "durable-state", "private-product-state"], "required_roles": ["operator"], "required_build_keys": [], "variant_build": true}
x-soulsteads-variants: ["workboard", "skillstore", "skillstore-python", "forge", "gateway", "router"]
---

# WEB-MODE-01: Default, opt-out and re-enable

Source: [journeys/32-web-ui-controls.md](../journeys/32-web-ui-controls.md)

**User job:** Choose whether a supported service exposes its browser interface and restore it without losing fixture state.

**Products:** Workboard, Skillstore, Forge, Gateway, Model Router

**Role:** Local fixture operator with product-specific credentials and authority to restart the disposable service.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** workboard, skillstore, skillstore-python, forge, gateway, router

### Preconditions / fixtures

- Record the exact build, documented start command, UI URL, API endpoint and process identity for each variant. Use a separate temporary state directory or volume, synthetic credentials and an unused loopback port. Skillstore's Rust and Python servers are separate variants.
- Forge needs an isolated dedicated PostgreSQL database and private home; Router needs a reviewed disposable policy, private operator key and controlled local backend. Gateway uses a synthetic policy and private admin credential. Workboard and Skillstore use their own disposable databases or registries.

### Steps

1. Start the chosen product using its documented default service command, without a UI override. Open the actual UI in a clean browser and record its title, sign-in state, listener and product identity.
2. Sign in with the product's fixture credential where applicable and create or seed one harmless identifiable record through its documented path. Record its ID without recording the credential.
3. Stop the service gracefully and restart the same state with `--no-web-ui`; request the UI document and representative asset, then inspect the still-running service and documented API.
4. Restart with `SOULSTEADS_WEB_UI=false` and no flag; repeat the same UI and API observations. Test a supported true value and an invalid value separately, and verify the explicit disable flag takes precedence where documented.
5. Stop and restart with the default or explicit supported enabled setting, using the original state. Open the actual UI and sign in normally.
6. Find the same fixture record or authoritative state after re-enabling, and verify the API and browser observations agree. Record separate results for each variant and flag/environment lane.

### Expected results

1. The default service presents the chosen product's real browser interface and its normal sign-in or access state on the recorded listener.
2. The harmless fixture has an identifiable source record and no secret is included in the evidence.
3. The flag suppresses the UI document and assets while the product's documented service/API remains available with its existing access controls.
4. The false environment value has the same documented effect; supported true values retain the default, invalid values are refused, and the flag's documented precedence is observed.
5. Re-enabling restores the normal UI and its native sign-in without creating a replacement state store.
6. The same record or source state survives and agrees across supported UI and API observations; each product and configuration lane has its own evidence.

### Negative / recovery cases

- Use a malformed setting only on an isolated startup; record an explicit refusal rather than assuming a secure default. Do not weaken authentication to make an API check succeed.
- If a product's selected build lacks an advertised control, record a target failure; missing database, backend or supported runtime is blocked, not a pass.

### Pass criteria

- Default, flag, environment and re-enable behavior is observed on the exact build, with original fixture state retained.
- Disabled pages/assets are unavailable and the corresponding authenticated service remains usable where its documented contract provides an API.

### Fail criteria

- UI remains reachable after opt-out, setting errors are silently ignored, state is replaced, or authentication is weakened.

### Blocked criteria

- A required disposable product runtime, database, credential, policy or supported browser is unavailable.

### Evidence

- Build provenance, redacted startup configuration, sanitized response statuses, screenshots, fixture ID and restart observations; no bearer keys or passwords.

### Cleanup

- Stop only the test processes and remove only their disposable state after evidence is saved.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
