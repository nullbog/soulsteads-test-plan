---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-51: Multiuser \u2014 Invitation expiry, duplicate redemption and last-owner safeguards"
description: "Executable Soulsteads test case UI-ACCEPT-51."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-51"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 343
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["All named-account workspace products"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-51: Multiuser — Invitation expiry, duplicate redemption and last-owner safeguards

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Invitation expiry, duplicate redemption and last-owner safeguards without exposing or changing another user's resources.

**Products:** All named-account workspace products

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A owns the fresh invitation target WA; B starts without membership. Use separate fresh targets with no recipient membership for the expired, revoked and wrong-role controls. Use only documented membership operations and two independent fixture clients.
- Primary observation surface: Actual human membership administration UI and supported service endpoints. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A creates an unused invitation for B with explicit scope and expiration. Record its grant and audit baseline without retaining the proof in evidence.
2. From two independent fixture clients for B, concurrently redeem the same unused invitation; read grants and audit as A. On independent fixtures, try an expired invite, a revoked invite and redemption for a role different from the invitation grant using the supported membership interface. Read membership and audit after each control.
3. Attempt to remove or demote the final owner in WA, including concurrent authorized owner-role changes in a fixture with two owners; observe one consistent allowed outcome or refusal.
4. Restart and inspect membership list/audit, test B's correct login and forbidden scope; keep owner recovery documented without leaking proof.

### Expected results

1. The unused invitation is scoped to the intended workspace, role and expiration.
2. Exactly one concurrent redemption yields one membership and audit grant. Expired and revoked invitations grant nothing. The wrong-role control produces no unauthorized role, extra membership or extra grant. If the documented interface redeems the invited role instead, verify only that exact role and one corresponding grant.
3. The final owner remains; concurrent owner-role transitions do not leave the workspace ownerless.
4. Restart preserves the admitted membership and audit, B authenticates only within its grant, and no invitation proof is exposed.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Invitation bound to intended workspace/role/recipient and expiry, single-use even across racing acceptance.
- Last-owner rule protects recoverability under concurrent membership changes, no lost owner or implicit privilege promotion.
- Revoked/expired invites and memberships stay invalid after restart.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Expired or reused proof grants membership, unauthorized role promoted, workspace loses its last owner, or invite secrets leak.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Invite lifecycle status not token, member/role revision and race outcome, two UI sessions and audit readback.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
