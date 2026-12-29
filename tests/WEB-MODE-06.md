---
type: "Soulsteads Test Case"
title: "WEB-MODE-06: Isolate concurrent product browser sessions"
description: "Executable Soulsteads test case WEB-MODE-06."
tags: ["soulsteads", "test-case", "32-web-ui-controls", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "WEB-MODE-06"
x-soulsteads-source: "journeys/32-web-ui-controls.md"
x-soulsteads-phase: "32-web-ui-controls"
x-soulsteads-order: 271
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Workboard", "Skillstore", "Forge", "Gateway", "Model Router", "Messaging"]
x-soulsteads-role: "Separate disposable product owners and an unauthenticated browser user."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "docker", "podman"], "required_receipts": ["two-product-sessions", "private-product-state", "anonymous-control", "session-expiry"], "required_roles": ["owner", "operator"], "required_build_keys": ["messaging", "workboard"], "min_builds": 2}
x-soulsteads-variants: ["chromium", "webkit"]
---

# WEB-MODE-06: Isolate concurrent product browser sessions

Source: [journeys/32-web-ui-controls.md](../journeys/32-web-ui-controls.md)

**User job:** Use multiple product interfaces on the same local host without one product changing another product's session or authority.

**Products:** Workboard, Skillstore, Forge, Gateway, Model Router, Messaging

**Role:** Separate disposable product owners and an unauthenticated browser user.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** chromium, webkit

### Preconditions / fixtures

- Run Messaging and Workboard simultaneously on distinct loopback ports with isolated disposable state, native owner credentials and identifiable private fixture records. Additional independently authenticated products may be tested separately. Record exact builds and URLs; no credentials or cookie values may appear in evidence.
- Use the actual named browser engine in a clean profile. Run WebKit independently only if its supported engine is installed; a user-agent change is not an engine test.

### Steps

1. Open each product in separate tabs of the same clean browser profile and confirm the anonymous access boundary for its private fixture.
2. Sign in to each product with its own owner credential and read its own identifiable private fixture. Alternate between tabs and refresh both.
3. Sign out of one product and revisit its private fixture, then refresh the other product and inspect its fixture without signing in again.
4. Sign back into the first product, then expire or revoke only its session by a documented method. Repeat the private reads in both tabs and record each outcome.
5. Open a separate clean browser profile and attempt the same private reads without credentials; then sign in only to one product and retry both.
6. Repeat with the product roles reversed and record each build, browser engine, port and access result separately.

### Expected results

1. Neither private fixture is disclosed to the clean profile before its native authentication.
2. Each owner sees only its own product's fixture and both authenticated sessions remain usable while alternating tabs.
3. The signed-out session no longer reads its private fixture; the other product's independent session retains its intended access.
4. The expired or revoked session is denied according to its native contract and the other product's session remains usable.
5. The separate profile has no inherited authority; authenticating to one product does not authenticate it to the other.
6. Both directions preserve the documented session and role boundaries, including when products share a host but use different ports.

### Negative / recovery cases

- A missing or revoked session is a negative control. Restore only the disposable owner's normal login; do not alter cookie settings or authentication to obtain a pass.
- If a build lacks a documented way to expire or revoke one session, record that step as blocked rather than treating sign-out as expiry evidence.

### Pass criteria

- Concurrent logins, sign-out, individual session expiry and anonymous controls preserve each product's authority in both directions for the actual selected browser engine.

### Fail criteria

- A product grants another product's authority, discloses a private record anonymously, or its session is unintentionally lost or changed by another product's sign-out or expiry.

### Blocked criteria

- Two supported authenticated products, private fixtures, the selected browser engine or a documented session-expiry method are unavailable.

### Evidence

- Product/build identities, actual browser engine, sanitized URLs and access outcomes, fixture identifiers and redacted screenshots; never retain cookies, passwords or keys.

### Cleanup

- Sign out, stop only the fixture services and remove the disposable profiles and state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
