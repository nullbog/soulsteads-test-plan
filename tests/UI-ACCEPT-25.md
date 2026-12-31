---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-25: Multiuser \u2014 Deny cross-workspace reads, lists, filters and streams"
description: "Executable Soulsteads test case UI-ACCEPT-25."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-25"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 317
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["All products with resource API/UI"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-25: Multiuser — Deny cross-workspace reads, lists, filters and streams

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Deny cross-workspace reads, lists, filters and streams without exposing or changing another user's resources.

**Products:** All products with resource API/UI

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- For each resource type create paired synthetic markers A/B plus shared allowed resource. Fixture includes at least one valid response and a real denied request. Use approved disposable endpoints only; never enumerate real IDs.
- Primary observation surface: Actual supported UI plus authenticated service endpoints, MCP/CLI if exposed. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A lists/searches/filters/paginates own resources and opens allowed detail, export and live stream where supported; record positive control.
2. B searches for A marker, queries known exact A fixture ID through documented API and uses A deep link; try list/filter/pagination cursor from A only as authorized test fixture.
3. B requests supported export/attachment/stream, audit and status views for A fixture and compares denied result to own resource success; reconnect any live stream.
4. Repeat after switching to shared workspace and after B membership revocation; inspect response text/counts/cursors/suggestions and service diagnostics for other tenant markers.

### Expected results

1. A’s allowed search, page, detail, export and stream each return the same authorized fixture marker on supported surfaces.
2. B receives the documented denial or own-scope result without A’s marker, foreign ID metadata or usable A cursor.
3. On supported surfaces B can retrieve its own result but receives no A payload after denial or stream reconnect.
4. Switching and revocation reveal no foreign marker in response metadata, counts, cursors, hints or exposed diagnostics.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- All applicable direct, list, search, cursor, export, attachment and stream surfaces enforce same scope; no counts/metadata leakage.
- B's own positive control works; denial is not inferred from missing UI alone.
- Revoked token/session cannot fetch subsequent frames; any already-delivered content is not claimed undone.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-tenant marker, ID, count, file, cursor, log or stream event leaks; unauthenticated error reveals resource existence or denied test is misclassified.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Two authorized positive/negative response pairs per applicable surface, redacted UI/API/stream/status evidence and actual IDs (synthetic).
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
