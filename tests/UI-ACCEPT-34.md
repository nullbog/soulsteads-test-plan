---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-34: Multiuser \u2014 Messaging cross-backend and queued turn authority"
description: "Executable Soulsteads test case UI-ACCEPT-34."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-34"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 326
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-34: Multiuser — Messaging cross-backend and queued turn authority

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Messaging cross-backend and queued turn authority without exposing or changing another user's resources.

**Products:** Agent Messaging

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Disposable workspace with two approved backend aliases A/B and distinct private markers; one authorized agent principal per workspace; delayed first reply fixture; actual supported switch/context mode only.
- Primary observation surface: Documented chat command/CLI/API plus controlled local provider fixtures. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Send one marker in WA and WB; keep same alias display labels; verify current effective model/backend and credentials reference.
2. Use supported backend selection by WA owner; show ordinary selection does not disclose another conversation or context without explicit authorized transfer.
3. Queue a harmless controlled turn, revoke sending principal mid-queue; attempt foreign cancel/retry/resume while own turn pending; compare provider call counters.
4. Restart only idle or controlled interrupted fixture; verify queued job's documented disposition, no duplicate reply/automatic context re-export; inspect exact saved binding.

### Expected results

1. Each turn goes to its expected private binding despite identical backend labels.
2. The authorized backend change records the selected route without disclosing or transferring unrelated conversation context.
3. The revoked queued operation and foreign controls start no unauthorized provider call; each pending result is accounted for.
4. The persisted binding and queue disposition match the documented recovery path, with no duplicate reply or context export.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Per-workspace backend config, turn queue, cancellation and context transfer scoped to actor and approved explicit rule.
- Denial or revocation prevents new dispatch; already in-flight effects reported truthfully.
- Resume/retry does not silently replay or substitute provider/model.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Another user's credentials/context transferred, cancel affects wrong turn, auto retry duplicates provider call, or hidden fallback.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Controlled backend request count, session and binding IDs, exact request/cancel result and redacted receipt.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
