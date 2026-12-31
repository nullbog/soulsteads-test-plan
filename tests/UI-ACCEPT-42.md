---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-42: Multiuser \u2014 Home private Git/profile, settings and credential bindings"
description: "Executable Soulsteads test case UI-ACCEPT-42."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-42"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 334
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Home"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-42: Multiuser — Home private Git/profile, settings and credential bindings

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Home private Git/profile, settings and credential bindings without exposing or changing another user's resources.

**Products:** Agent Home

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two distinct OS users or qualified per-home workers A/B with same agent/profile name, separate private Git home roots and synthetic secret alias. Linux Secret Service only where supported; other platform capability separately blocked.
- Primary observation surface: Documented local CLI; optional managed catalog/remote UI future only. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Create both private Homes through documented CLI, inspect own manifest and Git history; make distinct harmless config change in each.
2. Plan/apply own settings update and inspect revision; attempt known foreign fixture Home/path via authorized managed interface where implemented, not arbitrary shell under owner's UID.
3. Test scoped credential alias resolution using synthetic values without exposing them; export own portable definition, verify credentials/native sessions excluded; attempt B access to A catalog/file alias.
4. Revoke explicit share and restart managed catalog or local profile launcher; verify private data/digests unchanged and no credential transfer across home or process.

### Expected results

1. Each private Home records its own identity, history and distinct configuration marker.
2. The authorized revision advances only its own Home; the documented managed interface denies the foreign fixture.
3. Export contains the authorized portable definition but no resolved secret or native session, and B cannot resolve A’s private alias.
4. After revoking the share and restarting, private paths and digests retain their expected values without credential transfer.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Local standalone remains CLI/no service; managed mode scopes profiles and settings to owner/workspace.
- Real worker identity and credential store boundaries respected; portable Git/export excludes secrets/native sessions.
- No cross-home access/read/plan/apply or alias/credential transfer through managed API.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Wrong Home mutated, unauthorized data in export, credential read under wrong actor, or identical UID treated as strong multi-tenant proof.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- OS identity/home paths (synthetic), manifest/Git revision, sanitized plan/apply and export hash, vault metadata not value.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
