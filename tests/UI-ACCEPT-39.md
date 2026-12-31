---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-39: Multiuser \u2014 Forge workflow, schedule, approval and effect ownership"
description: "Executable Soulsteads test case UI-ACCEPT-39."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-39"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 331
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Forge"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-39: Multiuser — Forge workflow, schedule, approval and effect ownership

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Forge workflow, schedule, approval and effect ownership without exposing or changing another user's resources.

**Products:** Agent Forge

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Dedicated disposable Forge supported hybrid home/database, A/B actors with distinct capabilities, same schedule name across candidate tenant workspaces, harmless echo/fail and local mock effect (no external provider). Named multiuser target separately blocked until supported.
- Primary observation surface: Browser dashboard + documented CLI/API/MCP; current DBOS PostgreSQL hybrid. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A and B create own harmless workflow/schedule through documented interface, run and inspect actual run/steps/evidence, verify actor scope.
2. Authorize one mock approval step, use B's own capability to read/decide only intended resource; attempt A approval/run logs/schedule edit from B denied.
3. Interrupt one controlled executor or lose response after mock effect; restart using same home/database, read durable receipt and unknown state; do not replay effect blindly.
4. Revoke actor/grant then trigger own/foreign schedule or retry; compare controlled run/effect counts and observer visibility; distinguish missed schedule tick behavior.

### Expected results

1. Each workflow produces its own actor-bound run, steps and evidence without affecting the other workspace.
2. Only the bound approval may progress; foreign logs, decisions and schedule edits remain unavailable.
3. The same home reports the true durable receipt or unknown state after interruption, without an unapproved replay.
4. A revoked grant cannot start a new run, observer views remain scoped, and the scheduler records missed ticks separately from effects.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Workflow/schedule/run/approval/receipt scoped to actor/workspace, no cross-actor history or decisions.
- Recovery respects supported executor's single owner and effect receipt; at most one authorized mock effect.
- Current hybrid retained; SQLite-only executor never falsely qualified.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Unauthorized schedule/effect/approval, duplicate replay on restart, cross-tenant logs, or hybrid treated as SQLite-only.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Exact DBOS/DB/config version, run/occurrence IDs, approval/effect counts, restart and readback logs.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
