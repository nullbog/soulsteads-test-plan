---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-23: Multiuser \u2014 Bootstrap, invite and independent login"
description: "Executable Soulsteads test case UI-ACCEPT-23."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-23"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 315
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["All products with human account surface; Manager", "Workboard", "Messaging first"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-23: Multiuser — Bootstrap, invite and independent login

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Bootstrap, invite and independent login without exposing or changing another user's resources.

**Products:** All products with human account surface; Manager, Workboard, Messaging first

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Separate A and B browser profiles, fresh workspace WA/WB, one owner bootstrap proof; B invited only by owner. Use current supported account workflow; if product has only access key/singleton owner mark target lane blocked until named account support.
- Primary observation surface: Two actual browser sessions; CLI-only account workflow if explicitly supported. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Complete private first-owner bootstrap with A; reload and sign in as A, inspect stable principal and initial workspace.
2. A invites B with the documented membership mechanism; B signs in in independent browser and creates/joins WB according to policy.
3. Open each user's own resource and shared membership view; record which workspace is selected and who is signed in.
4. Sign B out, verify A remains signed in; repeat bootstrap proof after use and confirm no new owner is created.

### Expected results

1. A can reload and sign in as the same stable principal in the initial workspace.
2. B redeems the scoped invite in a separate session and receives the recorded WB membership or ownership, not A’s identity.
3. Both own-resource reads resolve to the signed-in identity and selected workspace; the shared view exposes only the assigned membership.
4. Signing out B leaves A authenticated; used bootstrap cannot create another owner.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- A and B are separately authenticated; stable identities and membership are visible without sharing passwords or cookies.
- Single-use bootstrap cannot create a second first owner; independent login/logout observable.
- A and B have distinct own workspaces and explicit membership only.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Shared owner key is treated as two humans, second bootstrap works, credentials appear in evidence, logout affects wrong account.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Before/after independent browser profiles, principal IDs, invitation lifecycle, sanitized membership screen.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
