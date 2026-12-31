---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-38: Multiuser \u2014 Skillstore catalogs, proposal and reviewer tenancy"
description: "Executable Soulsteads test case UI-ACCEPT-38."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-38"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 330
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Skillstore"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-38: Multiuser — Skillstore catalogs, proposal and reviewer tenancy

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Skillstore catalogs, proposal and reviewer tenancy without exposing or changing another user's resources.

**Products:** Agent Skillstore

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two private registries/workspaces and one shared approved catalog where supported; same skill name/version, distinct content hashes. Separate author and reviewer principals; synthetic harmless skill with no scripts.
- Primary observation surface: Browser registry, supported API/CLI/MCP and native install receipt. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A submits skill proposal to WA; B submits same name/version in WB; browse each catalog and inspect own proposal and diff.
2. B attempts WA review/download/install/audit via known fixture ID with no membership; compare positive own proposal operation; approve only explicitly shared reviewed skill in WS.
3. Verify author cannot self-approve where independent policy applies, stale review after revision changes denied; retrieve approved package and digest in authorized Home/agent library.
4. Revoke shared membership, retry download/install and inspect metadata/audit; restart registry and verify existing package access follows documented policy (installed file not magically revoked).

### Expected results

1. Each catalog lists only its own proposal and exact revision despite matching display identity.
2. Foreign operations fail while the corresponding own operation and explicitly granted shared review succeed.
3. Self-approval and stale approvals are refused; the retrieved authorized package matches the independently reviewed digest.
4. Revocation prevents new scoped download/install where declared, audit survives restart and existing installed bytes are not falsely described as revoked.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Proposal, catalog version, reviewer and artifact ownership kept by workspace; shared immutable package only when explicitly allowed.
- Review revision and independent identity enforced; denial produces no publication/install.
- Native install receipts and audit scoped; no false claim that revoke removes previously installed local files.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Foreign skill content/diff/hash/receipt leaked, self-review bypass, unauthorized install, or payload substituted by same label.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Proposal/review IDs, content/digest, browser/API/MCP status, native install receipt and unchanged unauthorized roots.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
