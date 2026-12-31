---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-33: Multiuser \u2014 Messaging private chats, explicit shared room and connector binding"
description: "Executable Soulsteads test case UI-ACCEPT-33."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-33"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 325
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging"]
x-soulsteads-role: "A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-33: Multiuser — Messaging private chats, explicit shared room and connector binding

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Messaging private chats, explicit shared room and connector binding without exposing or changing another user's resources.

**Products:** Agent Messaging

**Role:** A and B as distinct authenticated humans, with separately scoped agent/service and machine principals where applicable. Use only the role needed for this case.

**Human gate:** true (the owner approves only the exact disposable fixtures, test identities and controlled effect; no production or external-account action).

**Automation class:** journey

**Severity:** P0

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md); record exact released artifact or source SHA, supported interface, storage backend and schema, environment, role/principal/workspace and case-preflight receipt.
- A/B separately authenticated humans, own private conversations with same agent display name, WS shared room, two connector installation identities; scripted local backend/controlled chat app fixture, no real external account.
- Primary observation surface: Web workspace plus headless CLI and approved synthetic connector fixture. Use the actual documented operation for this exact build; never invent UI labels, CLI options or routes. If an asserted target capability is absent, mark its lane blocked until implemented; if advertised supported, absence is a failure.

### Steps

1. A and B each send unique marker and receive genuine controlled local reply in own chats; record backend session binding, not just UI history.
2. Share a WS chat/room explicitly; send through authorized fixture accounts, verify shared thread behavior and other private chats remain private.
3. B attempts A chat/history/attachment/export/stream/cancel/resume and backend config from own session through documented UI/API; verify denied and no provider turn/delivery.
4. Restart test service; reopen each own conversation, check marker and binding, verify no old-turn replay; revoke G installation or member and inspect subsequent delivery/authorization.

### Expected results

1. Both own chat replies contain their intended marker and the reported session bindings are distinct.
2. Only the explicitly shared conversation is visible and usable by both allowed fixture accounts.
3. No private payload, config data, mutation, provider invocation or foreign delivery is observed for B’s denied requests.
4. Restart preserves each own chat and binding without replay; the revoked installation or member cannot deliver or receive new scoped work.

### Negative / recovery cases

- Test only the specifically named synthetic foreign IDs, controlled failures and authorization checks above. Check an own-resource positive control, actual denial and unchanged authoritative state, not just an absent UI button or timeout.
- Keep released, exact source, SQLite/PostgreSQL, real worker, and fixture-only outcomes separate. Do not weaken authentication, TLS, host policy, sandbox or credential boundaries; report uncertain results before retry.

### Pass criteria

- Private chats, explicitly shared rooms and allowed connector installation scope distinct, exact backend bindings do not collide.
- A/B own positive controls and shared room reply actual; denied requests create zero controlled turns or deliveries.
- Restart preserves own state, revoked identity cannot send/cancel/read foreign conversation.
- Each applicable surface has an actual observed positive and negative outcome tied to this case's exact build/roles/fixture/backend; a blocked lane is never counted as pass.

### Fail criteria

- Private history or files leak, default empty allowlist admits multiuser unknown sender, wrong session resumes, or denied operation dispatches.
- Any criterion asserted without authoritative evidence, or any real unintended mutation, credential disclosure, cross-tenant data/effect or fabricated success fails the applicable lane.

### Blocked criteria

- Named target feature, approved identities/role, compatible build/backend, supported environment or controlled fixture not yet available. Record the exact missing prerequisite and whether release/source/preview was attempted; keep all independently testable lanes running.

### Evidence

- Two browser screenshots, controlled turn/delivery counters, opaque chat/session identity, redacted service receipts and restart proof.
- Record timestamp, exact build and selected backend/schema, synthetic fixture/principal/workspace resource IDs, expected vs observed positive and denied results, independent readback and links to redacted evidence. Never record tokens, passwords, API keys, enrollment codes or real personal data.

### Cleanup

- Stop and remove only approved disposable services, fixture identities/data and test credentials according to the supported procedure. Preserve redacted evidence; do not touch another user's or production state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
