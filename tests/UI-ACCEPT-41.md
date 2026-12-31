---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-41: Multiuser \u2014 Gateway scoped external-action approval and receipts"
description: "Executable Soulsteads test case UI-ACCEPT-41."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-41"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 333
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Gateway"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-41: Multiuser — Gateway scoped external-action approval and receipts

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Gateway scoped external-action approval and receipts without exposing or changing another user's resources.

**Products:** Agent Gateway

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two owner/workspace principals or future target blocked; distinct allowed fixture capability and target with synthetic credential refs; no real external service or write.
- Primary observation surface: Documented operator UI/CLI/API/MCP and local controlled mock destination. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A issues narrow worker grant to one harmless mock operation; verify G can request and approved A decision produces one receipt/effect.
2. B tries A operation, approval ID, receipt lookup and credential reference from own grant; confirm denial before mock call; B own positive mock control succeeds.
3. Revoke G or change target/revision before approved decision; replay approved request/receipt with B identity or stale grant; verify no second effect.
4. Simulate timeout after mock external effect; inspect durable receipt/unknown outcome before deciding recovery; restart and verify cross-user state/audit hidden.

### Expected results

1. One authorized worker request and exact A approval yield one mock effect and one matching receipt.
2. B is denied before the effect seam and its independently authorized positive control succeeds.
3. Revoked or stale approvals and foreign receipt reuse cause no additional mock effect.
4. Recovery preserves the recorded receipt or explicit unknown without replay; audit and effect records stay tenant-scoped after restart.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Capability, approval, credential reference, effect and receipt belong correct principal/workspace/target/revision.
- Denied/revoked/stale/replayed requests yield zero extra effect; uncertain outcome is not automatically retried.
- Gateway does not broaden credential custody or grant arbitrary external action.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Foreign approval/read/execution accepted, credential revealed, duplicate mock mutation, or uncertainty called rollback.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Mock endpoint count, redacted approval and receipt IDs/revision, exact actor and audit output.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
