---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-50: Multiuser \u2014 Forge Plugins inherit job and workspace grants"
description: "Executable Soulsteads test case UI-ACCEPT-50."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-50"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 342
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Forge Plugins and Agent Forge"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-50: Multiuser — Forge Plugins inherit job and workspace grants

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Forge Plugins inherit job and workspace grants without exposing or changing another user's resources.

**Products:** Forge Plugins and Agent Forge

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two fixture actors/workspaces with same plugin name, one approved immutable plugin/version and explicit host-grant scope. Use only a benign local mock plugin and no production credentials; if framework cannot support per-workspace plugin admission, target lane blocked.
- Primary observation surface: Actual supported installed plugin through local fixture host, no third-party provider. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Install or enable approved fixture plugin in WA only using documented owner procedure; verify A's qualified job can call it with intended scope.
2. B views own plugin catalog and tries WA plugin/version/action through own worker grant, then runs an own allowed benign action; inspect actual plugin invocation counters.
3. Change grant/config version or revoke A's plugin permission while a controlled job is queued; verify execution rechecks permission without granting raw credentials or host commands.
4. Restart host with preserved plugin/receipt state; confirm no cross-workspace plugin output/receipt and no duplicate uncertain action.

### Expected results

1. Only the authorized WA fixture job invokes the pinned plugin release under the expected grant.
2. B’s own control increments its counter; foreign plugin execution increments none.
3. Queued work rechecks the changed grant or version before invocation; no raw credentials or host command privilege is added.
4. Restart preserves authorized receipts and neither leaks output nor duplicates uncertain effects.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Plugin inherits owning product actor/workspace/operation grant, version bound to admission.
- Denied or revoked plugin calls cause zero invocation, and plugin cannot receive broad shared database or host-secret authority.
- Existing explicitly approved standalone plugin path remains intact; no mandatory DB for a plugin library.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Foreign plugin call/output, arbitrary host command or database credential exposed, stale grant executes, or uncertain effect replayed.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Approved plugin version/digest, controlled invocation count, actor/job/receipt and redacted host logs.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
