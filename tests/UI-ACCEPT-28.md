---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-28: Multiuser \u2014 PostgreSQL opt-in product roles and schema isolation"
description: "Executable Soulsteads test case UI-ACCEPT-28."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-28"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 320
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Products with qualified PostgreSQL backend; Forge current hybrid separately"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-28: Multiuser — PostgreSQL opt-in product roles and schema isolation

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** PostgreSQL opt-in product roles and schema isolation without exposing or changing another user's resources.

**Products:** Products with qualified PostgreSQL backend; Forge current hybrid separately

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Disposable operator-owned PostgreSQL instance, two products supporting backend, distinct nonowner/nonsuperuser runtime roles and dedicated migration role; synthetic row fixtures. No production DB. No invented flag; configured secret reference through supported docs.
- Primary observation surface: Official documented config/CLI, DB admin fixture and actual app operation. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Initialize each product using documented explicit PostgreSQL path, qualified schema/version, runtime role and migration role; capture safe redacted configuration and server version.
2. Exercise real authorized product read/write on each product, inspect schema ownership/grants using admin fixture.
3. Using each runtime role, attempt only a harmless read of the other product's known synthetic table and unauthorized fixture schema create/write; expect denial with no mutation.
4. Break product A's DB connection or supply invalid schema in a disposable config; confirm startup/readiness fails, no fallback SQLite/blank data, B stays available; restore approved config and re-read data.

### Expected results

1. Each service reports the exact opt-in DB, schema and version with separate runtime/migration roles.
2. Real product reads and writes succeed for each role; the fixture admin records matching non-owner runtime grants.
3. Both runtime identities receive permission denial on the foreign schema and restricted object writes; no object or row changes.
4. Only A reports not ready; no fallback database appears, B stays usable, and A recovers its original data after restoring configuration.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Each product can access only own objects; common DB convenience does not grant cross-product permission.
- Runtime role cannot perform unauthorized schema/migration grants; secrets absent from configs/screens/logs.
- Connection failure refuses service or operation explicitly, no fallback or data loss.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Shared superuser/owner runtime credential, cross-schema read/write succeeds, hidden fallback, or unverified TLS accepted.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- DB server/version and sanitized role/grant report, support matrix, actual application results and state digests, denial codes.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
