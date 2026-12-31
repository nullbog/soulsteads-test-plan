---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-31: Multiuser \u2014 Distinct execution identities and filesystem boundary"
description: "Executable Soulsteads test case UI-ACCEPT-31."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-31"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 323
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Manager", "Home", "Harness", "Computer", "Messaging workers"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-31: Multiuser — Distinct execution identities and filesystem boundary

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Distinct execution identities and filesystem boundary without exposing or changing another user's resources.

**Products:** Manager, Home, Harness, Computer, Messaging workers

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two approved local OS users or separately qualified isolated workers; distinct mounted roots, credential refs, harmless files with A/B markers. Same-UID lane explicitly reports trusted-local-only, not mutual tenant isolation.
- Primary observation surface: Actual separate OS user or isolated runtime fixture, scoped capability interface. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Register or launch separate A/B workers through documented path; attest actual OS identity/workspace mount/runtime and approved grants.
2. A agent reads its allowed marker via approved tool; B agent reads its own; test explicit shared single-file grant if supported.
3. Attempt only named denied foreign fixture path via normal supported capability, artifact read, job receipt and config export; inspect denial with no filesystem content returned.
4. Revoke shared grant, stop/restart only disposable worker, verify neither A/B files nor native session/credential refs become visible to the other.

### Expected results

1. A and B are bound to the intended distinct OS/runtime identities and private mounted workspaces.
2. Both workers retrieve only their authorized markers; a specifically shared marker is visible only through its named grant.
3. The supported denied operations return no foreign file, artifact, receipt or configuration contents.
4. Revocation survives worker restart and neither worker sees the other’s private files, sessions or credential references.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Actual worker identities and filesystem mounts enforce separation, not merely DB metadata checks.
- Same-UID mode labelled trusted local, not accepted as hostile tenant isolation.
- No access to another tenant's file, path metadata, credentials or engine socket; explicit shared artifact only.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- A cross-root capability succeeds, app claims DB alone isolates native tools, or sandbox is disabled to pass.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Actor-to-OS/runtime mapping, mount/owner proof, own and denied fixture read outputs and unchanged hashes.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
