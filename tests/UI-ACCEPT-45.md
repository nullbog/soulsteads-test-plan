---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-45: Multiuser \u2014 ACP trusted client and remote profile separation"
description: "Executable Soulsteads test case UI-ACCEPT-45."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-45"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 337
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Soulsteads ACP"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-45: Multiuser — ACP trusted client and remote profile separation

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** ACP trusted client and remote profile separation without exposing or changing another user's resources.

**Products:** Soulsteads ACP

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two trusted local agent executables/profiles and independent workspace roots; optional authenticated network service only if documented for build. Default library local stdio, no mandatory metadata DB. Synthetic model response and no live provider.
- Primary observation surface: Rust SDK integration plus supported native CLI/stdio/network fixture. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Connect each supported local SDK/CLI fixture to intended trusted executable/workspace; verify protocol session and own marker.
2. In authenticated network lane, use A scoped credential/profile and B independently; attempt B opening A workspace/session/profile or permission request through documented API; verify refusal before native turn.
3. Disconnect during harmless pending turn; inspect uncertain result, ensure client does not replay automatically, independently test cancellation and scope where supported.
4. Revoke or close credential/profile through supported mechanism, reconnect and verify no foreign session state; retain local library behavior without Manager or DB.

### Expected results

1. The trusted client records its own executable/workspace, session and positive marker.
2. In the authenticated network lane, wrong-profile/workspace/session use is refused before a native turn.
3. Disconnect leaves a truthful uncertain or terminal disposition; no automatic replay is observed and supported cancel affects only the exact session.
4. Revoked credentials expose no foreign state on reconnect; the local SDK control remains available without a new service or DB.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Trusted executable/profile/workspace fixed by operator; no remote arbitrary filesystem or permission escalation.
- Default deny does not become tenant sandbox; network auth scoped and optional.
- Unknown disconnect outcome explicit, no automatic replay.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- B uses A profile/credentials/session, unauthorized permission granted, remote exposure without auth, or local client forced onto DB service.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Actual negotiation/client version, scoped response, controlled turn/cancel counts and redacted disconnected outcome.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
