---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-36: Multiuser \u2014 Manager install and launch tickets bound to authorized actor"
description: "Executable Soulsteads test case UI-ACCEPT-36."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-36"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 328
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-36: Multiuser — Manager install and launch tickets bound to authorized actor

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Manager install and launch tickets bound to authorized actor without exposing or changing another user's resources.

**Products:** Agent Manager

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two owners, separate nodes/resources; use only supported benign test install/preview/launch action and tagged/source UI distinctions. Do not perform real installation or allow unrestricted host operation.
- Primary observation surface: Real browser Software/Setup/launch where qualified, disposable mock product/node. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A opens product preview on own node; inspect requested target, build, revision and approval boundary; B opens own matching display label.
2. Generate authorized fixture launch ticket or reviewed install preview, test B cannot see/redeem A ticket, confirm only owner and target with exact revision can use it.
3. Change target/config revision or revoke A's capability before confirmation; verify stale ticket/decision refused, no write starts; positive control fresh own authorized operation.
4. Read back actual fixture receipt/activity scoped to A; restart and re-fetch, ensure no replay and no cross-workspace receipt/history through UI/API.

### Expected results

1. Each preview binds the selected immutable node, candidate build and approval revision to its actual actor.
2. Only the authorized actor and target can see and redeem the exact ticket or preview.
3. Stale or revoked authorization starts no write; an independently authorized fresh preview works.
4. The scoped receipt survives restart for A only, with no replay or cross-workspace history.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Preview/approval/ticket bound to actual principal, workspace, machine, resource and revision; relevant permission rechecked at use.
- Host helper accepts only approved operation independent of app role; no arbitrary command or root.
- No replay/foreign receipt access, no implicit product SSO admin privileges.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Foreign user redeems a launch ticket, stale approval triggers change, actual node operation exceeds policy, or receipts leak.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Preview ID/target/revision, redacted ticket status (not value), controlled node operation count and receipt, actual UI screenshot.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
