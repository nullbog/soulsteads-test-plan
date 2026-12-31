---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-48: Multiuser \u2014 Cross-product identity federation, independent service credentials"
description: "Executable Soulsteads test case UI-ACCEPT-48."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-48"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 340
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Optional Manager/identity-provider integration across participant products"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-48: Multiuser — Cross-product identity federation, independent service credentials

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Cross-product identity federation, independent service credentials without exposing or changing another user's resources.

**Products:** Optional Manager/identity-provider integration across participant products

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Approved disposable identity provider or equivalent fixture and two independent product instances; A/B mapped by stable issuer+subject, same display names; independent product audiences/memberships. Not current mandatory architecture.
- Primary observation surface: Actual documented federation UI/protocol only when implemented; standalone controls. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A signs independently into two products via supported mapping; assign A/B different workspace roles; verify local standalone sign-in still works without Manager.
2. Use an A token/assertion intended for Product X at Product Y; use B display name equal to A; verify audience/subject and explicit linking rules refuse wrong identity.
3. Grant A access to shared resource in Y only; check X roles unchanged, then revoke A membership in Y and observe logout/reconnect behavior.
4. Restart one product or temporarily disconnect identity provider; observe explicit documented session/expiration policy, no automatic linking or silent admin fallback.

### Expected results

1. Independently mapped sign-in works for both products and preserves distinct roles and standalone login.
2. Wrong-audience assertion and equal-label B identity authenticate no unintended subject or tenant.
3. Only Y changes when the explicit grant is added or revoked, and Y’s reconnect follows its own scope.
4. Restart or unavailable identity service follows the documented session/expiry policy without linking or admin fallback.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Shared sign-in maps verified issuer/subject to local membership; no shared master cookie/bearer/password or implied admin role.
- Product-specific service credentials/audiences and revocation enforce scope independently.
- Standalone account setup remains available and no silent permissive fallback.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-product token accepted incorrectly, display name/email auto-links, revoked principal gains new access, or Manager becomes implicit superuser.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Actual issuer/audience configuration (redacted), principal IDs, browser/session responses and role readback.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
