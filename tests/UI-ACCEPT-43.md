---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-43: Multiuser \u2014 Harness run, session journal, evidence and worker fencing"
description: "Executable Soulsteads test case UI-ACCEPT-43."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-43"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 335
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Harness"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-43: Multiuser — Harness run, session journal, evidence and worker fencing

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Harness run, session journal, evidence and worker fencing without exposing or changing another user's resources.

**Products:** Agent Harness

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two private runtime roots, distinct A/B worker OS identities, controlled local model and workspace, same human-readable session/task label. No real model credentials. Local standalone existing scoped CLI baseline distinct from managed multiuser target.
- Primary observation surface: Actual CLI/TUI/ACP where supported; optional managed control-plane target. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. Run A and B independent harmless task, save own artifact and inspect exact session journal/evidence; verify correct working directory and provider fixture.
2. A delegates one scoped child/reviewer if qualified, B tries foreign session/watch/cancel/artifact/approval through managed and documented CLI/ACP route; verify no foreign output or model call.
3. Hold controlled pending task, revoke agent assignment or cancel; compare worker fence/receipt behavior and actual applied effects; another reviewer cannot act as original author.
4. Restart controlled worker, resume only exact own authorized session without duplicate effects; inspect unknown outcome before reexecution; shared artifact explicit and named.

### Expected results

1. Both journals identify the intended provider fixture, working directory, own artifact and distinct session.
2. Only the authorized child is admitted; B receives no foreign content and starts no foreign model call.
3. The authorization fence stops the pending effect where supported, and the independent reviewer cannot act as the original author.
4. Only the exact admitted session resumes after restart, with no duplicate effect or unapproved shared artifact.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Run/session/goal/approval/evidence access uses actual principal/workspace; native journals remain private to worker.
- Revocation and worker ownership prevent concurrent duplicate resume, wrong journal or tool grants.
- Standalone same-UID trust is explicitly not tenant sandbox.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Cross-agent journal/evidence leak, foreign cancel or approval accepted, duplicated effect, or unsupported isolation advertised.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Exact runtime/profile/worker identity, controlled model counts, session/run/receipt IDs and artifact hash, before/after restart.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
