---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-40: Multiuser \u2014 Router console and inference credential separation"
description: "Executable Soulsteads test case UI-ACCEPT-40."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-40"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 332
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Model Router"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-40: Multiuser — Router console and inference credential separation

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Router console and inference credential separation without exposing or changing another user's resources.

**Products:** Model Router

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- Two named operators or future target blocked; independent A/B inference keys for same display alias, own controlled local model targets and explicit shared target; secret refs separate. Use qualified release vs source UI.
- Primary observation surface: Actual console and documented inference HTTP API with controlled backend. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A and B inspect own console aliases/usage/diagnostics; each calls permitted inference endpoint and receives distinctive controlled fixture reply.
2. Use B inference key to access A target/console and attempt A alias bypass through virtual/shadow route; verify denial/no alternate backend dispatch; A own request still succeeds.
3. Rotate/revoke B key, test stale request/session/affinity/usage and configured quota; verify A's key and quota unaffected, no provider fallback.
4. Restart service and inspect policy revision, revoked key behavior, safe diagnostics export and auth state; shadow preview remains nonmutating.

### Expected results

1. Each scoped request yields its own controlled response and matching console/usage scope.
2. The foreign request is refused before backend dispatch, while the authorized A control still runs.
3. The revoked key cannot continue any old scope; A’s quota and route remain unchanged with no fallback calls.
4. Restart preserves policy and revocation, exported diagnostics remain safe, and shadow preview writes no effect.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Human console and inference workload credentials distinct; alias/target grants and quota/affinity scoped.
- No alternative dispatch for shadow/denied target, no cross-workspace status/usage/diagnostic leakage.
- Revocation & restart preserve policy without stale key fallback.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Inference token logs into console, foreign route executes, usage/affinity leaks, or hidden model substitution.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Actual request/backend counters, redacted auth results, alias/policy IDs, console/usage screenshots and restart proof.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
