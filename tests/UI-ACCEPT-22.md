---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-22: Multiuser \u2014 Standalone SQLite by default"
description: "Executable Soulsteads test case UI-ACCEPT-22."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-22"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 314
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Every stateful product (Forge exception)"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-22: Multiuser — Standalone SQLite by default

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Standalone SQLite by default without exposing or changing another user's resources.

**Products:** Every stateful product (Forge exception)

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Fresh separate OS login/home, no PostgreSQL reachable or configured; use release or named source per product. For Forge use its documented PostgreSQL/hybrid lane only; for library/local-only product no new server dependency.
- Primary observation surface: Installer, documented service/CLI; browser sign-in where shipped. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Install via documented supported path; record configuration/state/binary path and actual backend selection.
2. Complete first authorized operation, restart, reopen the same resource via real documented UI/CLI; inspect service-owned state and filesystem mode.
3. Attempt a second product install under same private root; verify separate files and previous resource hashes unchanged.
4. Stop unavailable external DB; explicitly choose PostgreSQL only in a supported isolated lane, verify default SQLite instance unaffected.

### Expected results

1. The declared standalone product selects SQLite and creates only its own configuration and state paths; the applicable exception is recorded separately.
2. The same resource ID and content reopen after restart; recorded storage ownership and mode match the supported private setup.
3. The second install has distinct state files and the first resource digest is unchanged.
4. A missing PostgreSQL service does not affect an existing SQLite instance; a qualified opt-in reports the explicitly chosen backend.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Default instance works with no external DB and preserves its own state; roles and data persist across restart.
- Product files are separate and owner-private; standalone CLI/local library remains usable with no Manager dependency.
- Forge current hybrid and local-only exception recorded, not labelled failed merely for an intentional design exception.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Default requires hidden PostgreSQL/Manager, writes another product's file, silently chooses another backend, or creates empty data after error.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Backend/version startup evidence, file path/mode/hashes, actual service and first-operation result.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
