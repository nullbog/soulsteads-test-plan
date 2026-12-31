---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-29: Multiuser \u2014 Backend equivalence, pooled scope and concurrent transactions"
description: "Executable Soulsteads test case UI-ACCEPT-29."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-29"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 321
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Products supporting both SQLite and PostgreSQL; Workboard/Messaging first"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-29: Multiuser — Backend equivalence, pooled scope and concurrent transactions

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Backend equivalence, pooled scope and concurrent transactions without exposing or changing another user's resources.

**Products:** Products supporting both SQLite and PostgreSQL; Workboard/Messaging first

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Equivalent synthetic fixture loaded separately via supported initialization in SQLite and PostgreSQL; A/B with independent memberships; one permitted contested revision/claim; barrier for two clients; no live workload.
- Primary observation surface: Real service/API and independent concurrent clients; no SQL mutation outside fixture. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Run the same authorized and denied CRUD/list/stream cases against both stores; normalize only generated IDs and timestamps.
2. Race two authorized same-resource claim/write/review operations at same revision using independent clients; record winner and loser and re-read exact state.
3. Interleave A/B requests over reused connection pool where supported; observe tenant scope on success, error and cancellation; repeat with both accounts same display names.
4. Restart each backend with preserved state, rerun conflict and denial, verify no double admission, stale lock or permission fallback.

### Expected results

1. The normalized authorized values and denied outcomes match per backend across all the exercised interfaces.
2. Exactly one client commits a successor at the contested revision; readback records one transition.
3. Pooled requests and error/cancellation responses remain tied to the authenticated fixture identity, including when names match.
4. After each backend restarts, stored state is unchanged and the repeated race and scope controls still yield one winner and no foreign access.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Same observable authorization, conflict and result contract across supported stores; exactly one winner when operation is exclusive.
- No cross-request workspace context survives pool reuse; inconsistent transaction state refuses work.
- Data and authorization survive restart, no duplicate irreversible effect.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Backend-specific authorization bypass, double claim/effect, pool scope leak, incomplete rollback or missing positive control.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Exact version, backend/schema, fixture seed, race barrier timestamps, transaction outcome and authoritative readback per backend.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
