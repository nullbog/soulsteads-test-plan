---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-49: Multiuser \u2014 Multiuser readiness, backup and evidence gate"
description: "Executable Soulsteads test case UI-ACCEPT-49."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "human"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-49"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 341
x-soulsteads-automation-class: "human"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Suite acceptance across all qualified products"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-49: Multiuser — Multiuser readiness, backup and evidence gate

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Multiuser readiness, backup and evidence gate without exposing or changing another user's resources.

**Products:** Suite acceptance across all qualified products

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** human

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Case-preflight receipts for two humans/two workspaces/shared membership/agent/machine, exact builds/backends and real runtime identity. Owner authorizes disposable migration/fault tests only.
- Primary observation surface: Independent real browser/CLI/API/MCP lanes and review of results. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Collect individual case results for applicable release and target/source lanes; for each product verify both positive and negative access evidence on actual public surface.
2. Review SQLite default and each explicitly supported PostgreSQL backend separately, including per-product roles/schema, restart/concurrency/revocation and backup/restore.
3. Review cross-file/credential/native execution isolation for real separate workers; treat same-UID fixtures as trusted-local only. Reject secret-containing evidence and unresolved unknown effects.
4. Independent reviewer reconciles per-product UI/CLI/MCP/API/background evidence, blocked lanes and actual supported release matrix; approve only exact build/platform/role/backend tested.

### Expected results

1. The evidence set has per-product build and lane receipts for each exercised positive and negative surface.
2. Each supported backend has distinct role, recovery, concurrency and revocation results, with unqualified backends marked blocked.
3. Worker isolation is backed by actual runtime identity and boundary evidence; same-UID results, secret-containing artifacts and unknown effects do not certify isolation.
4. The reviewer’s decision names only exact build/platform/role/backend combinations whose receipts support the claim.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- All claimed multiuser paths have actual observed allowed and denied results; unsupported target lanes explicitly blocked.
- No database-only proof substituted for runtime/file isolation; no merge/release claim from synthetic plan validation.
- Independent reviewer signs exact artifact/role/backend evidence with zero unmitigated tenant/credential leaks.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Any cross-tenant security failure, unknown actor/effect, fake result, hidden blocked lane, or unqualified shipped claim.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Case receipts, fixture identities, schema/backend and build matrix, redacted evidence links, independent reviewer decision.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
