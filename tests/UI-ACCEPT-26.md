---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-26: Multiuser \u2014 Role and resource mutation boundaries"
description: "Executable Soulsteads test case UI-ACCEPT-26."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-26"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 318
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Workspace-enabled products"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-26: Multiuser — Role and resource mutation boundaries

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Role and resource mutation boundaries without exposing or changing another user's resources.

**Products:** Workspace-enabled products

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A workspace owner, B member/read-only where supported; independent agent principal G with one explicitly scoped action; pair valid own and denied foreign edits. Model role names from actual product, not invented permissions.
- Primary observation surface: UI edit/approve controls and documented API/CLI/MCP writes. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Record exact product capabilities; A grants B only one resource read/review and G one mutation in WS.
2. B performs permitted action then attempts disallowed edit, deletion, invite/credential/config action and cross-workspace mutation using known synthetic IDs.
3. G performs its one approved action; attempt a distinct human-only operation in same workspace and a target in WB.
4. Read back durable state and audit actor/target/revision; change role from reviewer to read-only, confirm new attempts denied and no unauthorized changes occurred.

### Expected results

1. The stored grants identify only B’s named resource action and G’s single authorized mutation.
2. B’s allowed operation succeeds and each disallowed write leaves its target at the original revision.
3. Only G’s admitted operation changes state; human-only and WB operations record no effects.
4. Audit links the allowed change to its actual actor and revision; read-only downgrade prevents another write and retains the allowed state.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Only explicitly granted effects occur; browser disabled button is backed by server enforcement.
- Service and human actors remain distinct; denied attempts leave data unchanged.
- Audit records real principal, workspace, resource and decision without secrets.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- A client-provided workspace/role grants authority, unauthorized effect occurs, or audit misattributes agent as human.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Before/after object revision/digest and readbacks, UI control states, redacted authorized/denied service results.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
