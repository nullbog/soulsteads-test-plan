---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-46: Multiuser \u2014 Chat Connector installation identity and provider fixture isolation"
description: "Executable Soulsteads test case UI-ACCEPT-46."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-46"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 338
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Chat Connector"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-46: Multiuser — Chat Connector installation identity and provider fixture isolation

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Chat Connector installation identity and provider fixture isolation without exposing or changing another user's resources.

**Products:** Chat Connector

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two separate connector installation principals over documented synthetic fixture/approved controlled provider, same provider-room label but distinct installation IDs. Library has no standalone user/DB; hosting application owns tenant mapping.
- Primary observation surface: SDK fixture / actual embedding application, controlled local transport. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Start two approved fixture contexts with distinct installation identifiers; route distinct A/B messages and verify response events and acknowledgments scoped to origin.
2. Try a foreign installation's synthetic message callback/control/approval reference using ordinary fixture API under B identity; check no cross-installation dispatch or duplicate event.
3. Rotate/revoke B binding or disconnect B consumer; replay only explicit duplicate synthetic event to its own approved lane; verify dedup and no unauthorized action.
4. Restart hosting fixture with supported state and confirm A continues independently; no caller-supplied provider room alone establishes tenant membership.

### Expected results

1. Both acknowledgements and response events retain their own immutable installation identity.
2. The foreign fixture event causes no cross-installation dispatch or effect.
3. The revoked binding cannot act; the explicitly repeated authorized fixture event is recognized without a duplicate effect.
4. After restart A remains independently usable, and no membership is inferred merely from a provider room label.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Hosting application retains admission/identity/permissions; SDK does not imply account roles or DB support.
- Correct installation namespace and verified sender binding, no cross-message/control delivery; one consumer and no duplicate dispatch.
- Revocation/restart handled as actual supported behavior with unsupported provider lanes blocked.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Foreign event/credential/control accepted, provider room string grants scope, fixture advertised as live hosted bot.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Provider/fixture version, installation IDs, controlled event counters and delivery receipts, redacted logs.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
