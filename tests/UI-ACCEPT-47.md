---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-47: Multiuser \u2014 Website, setup documentation and release truth"
description: "Executable Soulsteads test case UI-ACCEPT-47."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-47"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 339
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Website and all product entrypoints"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-47: Multiuser — Website, setup documentation and release truth

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Website, setup documentation and release truth without exposing or changing another user's resources.

**Products:** Website and all product entrypoints

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** browser

**Severity:** P1

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Current exact website build and corresponding published product assets plus optional source target, desktop/mobile browsers. RFC and proposed pilot code not shipped by themselves.
- Primary observation surface: Actual website and tagged guides + controlled default/opt-in setup. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Open main website and product docs; locate supported standalone and multiuser/storage setup paths for each product, including Forge/SDK exceptions.
2. Compare displayed account/SQLite/PostgreSQL claims with exact released artifact help, tagged guide, actual local positive control and source commit where preview.
3. Check user can distinguish local same-UID trust vs strong multi-tenant execution and explicit shared workspace, database role/schema and no hidden mandatory Manager.
4. On mobile and desktop follow the relevant setup step, inspect unsupported backend/version error or clearly marked target; verify no false recommendation to turn off authentication/TLS.

### Expected results

1. The site and linked setup docs identify each currently supported product/backend and clearly distinguish exceptions.
2. Every public setup claim matches tagged help and observed local behavior or is visibly marked as target/preview.
3. Instructions distinguish same-UID trust from isolated tenants and describe optional database and Manager prerequisites accurately.
4. Mobile and desktop users reach the documented outcome or an explicit unsupported result without weakening authentication.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Only qualified modes are labelled shipped; unsupported target and current single-owner mode visible before install.
- Standalone default SQLite/no server explained with Forge/local-only exceptions and optional PostgreSQL explicit.
- Docs/website point to matching version and user can identify appropriate setup/authority.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Claims true multiuser because DB exists, hides prereqs, confuses source/preview with release, or recommends bypass.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- URL and exact release/source provenance, desktop/mobile screenshots and actual help/setup outcome.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
