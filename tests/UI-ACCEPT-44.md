---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-44: Multiuser \u2014 Computer persistent volumes, artifact permissions and browser handoff"
description: "Executable Soulsteads test case UI-ACCEPT-44."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-44"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 336
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Computer"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-44: Multiuser — Computer persistent volumes, artifact permissions and browser handoff

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Computer persistent volumes, artifact permissions and browser handoff without exposing or changing another user's resources.

**Products:** Agent Computer

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Separate qualified OS/rootless worker identities A/B, same display workspace name with own volumes/engine socket, synthetic files and offline browser report. Mac CLI alone not runtime; no public website or external action.
- Primary observation surface: Actual rootless Linux engine, documented CLI and stdio MCP, local viewer if supported. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Create and start own workspace on each worker, save unique artifact, observe own status and actual volume/container identity.
2. Grant A viewer browser and single artifact permissions; B tries A fixture file/receipt/status through managed path and own MCP, no exec grant; verify denial and own positive control.
3. Where viewer qualified, A takes control of same tab, B cannot reuse viewer credential/epoch or send input; revoke handoff and test stale control rejected.
4. Stop and restart each own workspace; confirm files survive and wrong-volume access denied; start one job with receipt and simulate disconnect; verify no duplicate job/effect on retry.

### Expected results

1. Each recorded workspace resolves to its own runtime/volume, status and unique file.
2. A’s approved viewer and artifact paths work independently of exec; B’s foreign receipt, file and status are denied.
3. A viewer transition works only at its current epoch and revoked control cannot send input.
4. Restart restores each original volume only; uncertain disconnect recovery uses the exact receipt and creates no duplicate job.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Actual guest/volume/engine isolation independent of database; same names and job IDs scoped.
- Browser/exec/artifact/receipt grants distinct; viewer takeover cannot cross users; receipts no replay.
- Mac/native preview limits explicit, no unsupported network/desktop claim.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-volume read/write, foreign viewer input, runtime socket exposed to tenant, duplicate job, or same-UID sharing called isolation.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Actual engine/UID, volume IDs, file hashes, viewer screenshot/action epoch redacted, job receipt and restart readback.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
