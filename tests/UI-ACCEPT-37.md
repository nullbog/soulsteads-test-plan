---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-37: Multiuser \u2014 Manager Vault and host policy non-regression"
description: "Executable Soulsteads test case UI-ACCEPT-37."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-37"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 329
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

# UI-ACCEPT-37: Multiuser — Manager Vault and host policy non-regression

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Manager Vault and host policy non-regression without exposing or changing another user's resources.

**Products:** Agent Manager

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Current single-owner Vault lane is separate baseline; target multiuser Vault is blocked until independently scoped identity/envelopes/leases exist. Two synthetic Vault aliases with distinct tenant markers; separate pinned disposable machine policy; no real credentials.
- Primary observation surface: Existing documented Vault UI/CLI and node enforcement, synthetic secrets only. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A creates or unlocks its synthetic Vault under authorized procedure; B signs in independently and checks own credential metadata only, never requests plaintext output.
2. Attempt cross-owner alias list/search/metadata, launch binding and SSH lease using documented UI/API with fixture IDs; verify denial and zero remote operation.
3. Revoke grant/logout/lock A; verify leases expire/revoke as documented, B's own approved operation unaffected; do not infer rollback of completed actions.
4. Restore standalone fixture or compare before/after Vault DB ciphertext metadata, host policy/pins and cache/lease state; no password/secret in evidence.

### Expected results

1. A’s synthetic Vault is usable; B sees only its own approved metadata and no plaintext is returned.
2. Cross-owner metadata and launch requests are denied and the mock remote-effect counter stays unchanged.
3. Revocation, logout or lock expires the intended lease without changing B’s authorized result or claiming rollback.
4. Ciphertext metadata, policy pins and lease state match the expected fixture state with no secrets in the evidence.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Named multiuser identity does not unlock global Vault or grant machine/host operation; each credential access explicitly scoped.
- Vault secrets stay encrypted/private, no cross-tenant plaintext or metadata, stale lease cannot start new work.
- Existing trusted standalone Vault behavior remains supported without new host privilege.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- B sees A's Vault entries/lease/credential, app role bypasses host node policy, shared decrypted identity, or raw secret in evidence.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Masked UI, redacted record/lease ids and denial results, host policy digest, ciphertext/no-plaintext audit.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
