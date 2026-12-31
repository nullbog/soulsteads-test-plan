---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-27: Multiuser \u2014 Session, service credential and membership revocation"
description: "Executable Soulsteads test case UI-ACCEPT-27."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-27"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 319
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Human sessions and workload tokens"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-27: Multiuser — Session, service credential and membership revocation

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Session, service credential and membership revocation without exposing or changing another user's resources.

**Products:** Human sessions and workload tokens

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A/B separate human sessions, G agent token and M machine identity; WS grant revision, active controlled stream/job if supported. No real provider; if new sign-in/federation is not implemented classify separate lane blocked.
- Primary observation surface: Two browsers, local product API/CLI/MCP and optional federation. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Sign in twice as A in independent browsers; create G and B grants in WS, verify one legitimate read or operation each.
2. Revoke B membership, then G credential, from authorized owner; use already-open B page/token, G connection and fresh request; inspect stream or pending job behavior.
3. Rotate or revoke one scoped credential as documented; verify old token fails, new scoped token works, unrelated A and M identities remain valid.
4. Restart service; verify revocation persists, old sessions follow documented lifetime and cannot resurrect removed scope; inspect unknown in-flight outcome rather than replay.

### Expected results

1. Both A sessions work; B and G each complete their intended own-scope positive control.
2. Existing B and G access no longer starts new work or yields fresh scoped data after revocation; accepted in-flight work has a recorded disposition.
3. The old credential fails, its replacement succeeds only within its grant, and A and M still pass their own controls.
4. Restart preserves the revocation and documented session lifetime; an unknown effect is not replayed.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Revocation immediately blocks new actions and scoped reads; active effects handled under documented safe boundary.
- Credential rotation affects only intended principal; unrelated identities and resources remain available.
- Restart never restores revoked membership/token; completed effects not claimed reversible.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Revoked identity starts new work, another user's credential is invalidated, session/access key shared, or a revoked grant returns after restart.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Redacted session lifecycle, decision timestamps, before/after grant revisions, control results and state/receipt readback.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
