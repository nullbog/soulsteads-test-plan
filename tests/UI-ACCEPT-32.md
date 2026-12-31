---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-32: Multiuser \u2014 Workboard workspace claims, evidence and independent reviewer"
description: "Executable Soulsteads test case UI-ACCEPT-32."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-32"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 324
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Workboard"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-32: Multiuser — Workboard workspace claims, evidence and independent reviewer

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Workboard workspace claims, evidence and independent reviewer without exposing or changing another user's resources.

**Products:** Agent Workboard

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- WA and WB each contain equal issue title, assigned worker/reviewer separately. Shared WS issue explicitly visible to B as reviewer. Exact product build supports workspace/agent scopes or future target blocked.
- Primary observation surface: Actual browser plus documented board CLI/API or MCP claim/review. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A sees WA issue; B sees WB issue; G claims only assigned WA issue; record lease/revision and real UI update.
2. G submits test-artifact/evidence receipt; independent B reviewer checks WS issue only, applies decision within grant; verify no self-review or foreign WA review.
3. Race claim or submit with two permitted clients using same revision; inspect exactly one accepted state transition and no duplicate activity.
4. Revoke worker/reviewer grant and attempt stale lease/receipt/action; restart then re-read own board state and event feed; negative foreign list/claim/review/export via supported API/MCP.

### Expected results

1. Each human sees their own board data and G claims only the assigned issue and exact revision.
2. The tracked receipt matches the artifact; the decision is from an independent, scoped reviewer and no unauthorized review is recorded.
3. The same-revision race records one accepted transition and no duplicate activity.
4. Revoked leases cannot submit after restart, own board and events remain readable, and foreign board actions remain denied.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Board's tenant, actor, lease, review and evidence boundaries survive across real UI/CLI; same issue IDs/title do not collide.
- Exclusive claim/revision winner is deterministic and independent reviewer required where policy configured.
- Revoked/torn claim cannot submit or close foreign issue; audit identifies actual actor.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-board evidence/claim/read leak, self-review accepted, stale lease writes, or duplicate closure.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Issue/lease/revision IDs, audit/event list, actual review outcome and persisted readback.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
