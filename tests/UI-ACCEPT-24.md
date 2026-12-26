---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-24: Multiuser \u2014 Workspace switch, shared membership and private resources"
description: "Executable Soulsteads test case UI-ACCEPT-24."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-24"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 238
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-severity: "P0"
---

# UI-ACCEPT-24: Multiuser — Workspace switch, shared membership and private resources

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Workspace switch, shared membership and private resources without exposing or changing another user's resources.

**Products:** Every workspace-capable product

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A owns WA and B owns WB; B explicitly invited to WS (A-owned shared workspace) as reviewer/member. Same display names in WA/WB/WS, separate synthetic markers and IDs; private resource in WS visible only to A.
- Primary observation surface: Browser selectors plus direct documented resource read via API/CLI. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Create a same-name resource in WA and WB; A and B open their own via visible navigation.
2. Invite B into WS with narrow read/review grant; B sees only deliberately shared WS resources, not A-private WS resource or WA.
3. Switch B between WS and WB; reload, browser back, deep link and cached navigation; verify exact selected workspace and resource IDs.
4. Remove B from WS while open in separate browser; inspect view/readback after refresh and reconnect; verify A's resources remain intact.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Workspace role takes effect only in its namespace; same-name resource selection follows exact ID and approved workspace.
- Shared access is deliberate and revocable; private resource stays invisible even inside shared workspace.
- No stale data flashes or invalid default workspace after change.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Membership implicitly exposes another workspace/private resource, stale selection gives incorrect ID, or revocation deletes owner data.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Screenshots for both sessions; selected IDs and role matrix, before/after resource hashes and revocation observations.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
