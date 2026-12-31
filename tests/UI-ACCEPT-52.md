---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-52: Personal assistant continues a task after the browser closes"
description: "Executable Soulsteads test case UI-ACCEPT-52."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "journey"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-52"
x-soulsteads-source: "journeys/42-multiuser-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 344
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Agent Harness", "Agent Workboard; optional Agent Manager."]
x-soulsteads-role: "Personal owner A, its explicitly assigned worker G-A, and an independent reviewer R-A scoped to the same approved workspace. Keep owner B with a separate workspace as a negative control; B does not receive results or monitor A's work."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["personal-sqlite", "team-sqlite", "team-postgresql"], "required_receipts": ["documented-backend-and-private-fixture", "controlled-browser-close-and-delivery"], "required_roles": ["owner", "worker", "reviewer", "unrelated-owner"], "required_build_keys": ["messaging", "harness", "workboard"], "variant_is_lane": true}
x-soulsteads-variants: ["personal-sqlite", "team-sqlite", "team-postgresql"]
---

# UI-ACCEPT-52: Personal assistant continues a task after the browser closes

Source: [journeys/42-multiuser-acceptance.md](../journeys/42-multiuser-acceptance.md)

**User job:** Ask for a harmless task from personal Messaging, close the browser, and come back to independently reviewed evidence and one completion result without needing a database server or a Manager console.

**Products:** Agent Messaging, Agent Harness, Agent Workboard; optional Agent Manager.

**Role:** Personal owner A, its explicitly assigned worker G-A, and an independent reviewer R-A scoped to the same approved workspace. Keep owner B with a separate workspace as a negative control; B does not receive results or monitor A's work.

**Human gate:** true (approve the exact disposable task, worker/model and optional local notification fixture; no real provider credentials, external publication, or unsolicited message).

**Automation class:** journey

**Severity:** P0

**Variants:** personal-sqlite, team-sqlite, team-postgresql

### Preconditions / fixtures

- Follow the [multiuser fixture and deployment matrix](../docs/24-multiuser-conformance.md). Record exact installed Messaging, Harness, Workboard and optional Manager build/version, actual documented supported integration, worker identity, workspace/task IDs, expected artifact and independent evidence acceptance criteria. Fresh supported personal setup uses separate, private product SQLite state wherever supported, no external DB configured, no Manager prerequisite. Harness keeps its native files/journals under its approved worker; do not invent automatic integration or durable features that are not implemented.
- Use a controlled local model/harmless task fixture (e.g. generate and validate a short synthetic report), one scoped local work item and a separate reviewer. Reserve one approved local completion notice/delivery counter; use a controlled destination, not an actual chat recipient or real outbound service. Keep B's unrelated task and marker in a separate fixture workspace.
- Primary observation: real Messaging browser, actual worker/Harness task and Workboard evidence/review UI or documented service/CLI, optional Manager read-only status. Mark each unsupported routing, durable background, review or notification surface blocked until qualified. A single prompt transcript is not proof of the cross-product journey.

### Steps

1. Start a disposable fixture for the selected documented variant. For `personal-sqlite` verify default private SQLite and no required Manager or remote DB. For `team-sqlite` verify scoped team membership and SQLite. For `team-postgresql` verify team membership and the explicitly configured PostgreSQL server, product role and schema without SQLite fallback. A signs into Messaging, submits one bounded synthetic task and reads back the admitted Harness run and Workboard item/assignee.
2. Close only A's browser tab/session (not the backend or browser process hosting the test service). Observe the actual Harness worker continues and produces the expected artifact and journal/receipt. Verify the Workboard worker posts the task's evidence against the same issue/revision; count one actual artifact/effect, not a promised result.
3. An independent authorized reviewer checks the artifact and records only the intended completion decision. A signs in again from a clean browser, opens the same saved conversation/task, and follows the evidence link to its exact reviewed Workboard submission and artifact. If notifications are supported, verify the expected result and recipient in a successful local delivery, and exercise ambiguous delivery separately. Record unsupported delivery as blocked, not as a successful notification.
4. Separately, if Manager reports this feature on the tested build, open its authorized view as A and check actual run stage, authoritative status source and last-check timestamp, without treating Manager as execution owner or a dependency. Try B's authorized own status and then known A task/evidence/notification fixture IDs as B, including supported direct read/stream surfaces; verify denial and no foreign content or notification.
5. Restart the disposable service at the documented safe checkpoint and reopen the exact task. Inspect Workboard receipt, Harness state and notification evidence; unknown delivery must not silently replay or resend. Execute and check each variant with its own fixture, task/run IDs and matching lane. A combined summary groups those independent records under a common test-campaign ID (`scope.run_id`) and consistent build baseline; it does not share or reuse any product run ID. Report different builds separately.

### Expected results

1. The accepted task is tied to the exact Harness and Workboard IDs and assignee. Personal SQLite uses no required Manager or remote database; team SQLite preserves the team scope in SQLite; team PostgreSQL uses its explicitly selected role and schema without fallback.
2. The actual browser closes before completion, and the same run produces one artifact and one Workboard evidence submission for the recorded issue revision.
3. An independent reviewer records the exact decision and the returning owner sees one matching scoped result. Its evidence link opens the independently reviewed Workboard submission and matching artifact for the same admitted run; a broken or mismatched link fails. A supported delivery positive control produces exactly one notice and receipt for the expected recipient and result. An independent ambiguous control remains explicitly unknown without a silent resend.
4. Optional Manager status reports source/stage/check time without becoming an execution dependency; B’s own control succeeds and A’s scoped data stays hidden.
5. The recovered run, receipt and committed effect are unchanged; ambiguous delivery is not automatically retried and each deployment scope produces a separate run record.

### Negative / recovery cases

- User closure must not cancel valid delegated work or create a second run when returning; if a supported operation explicitly requires continued user interaction, mark the autonomous target lane blocked, not a pass.
- Wrong workspace/agent or revoked grant must not send a completion, leak evidence or authorize an unrelated action. A timeout or missing response alone is not proof of denial. Do not replay a potentially delivered message simply because its acknowledgment was lost; inspect actual delivery counter and durable outcome.
- Do not start a real connector, expose a local listener, weaken client/host/model permissions or invent an automatic review/notification path to pass the case.

### Pass criteria

- Fresh personal path works with qualified default SQLite products and no required Manager or external database server; actual A task is admitted once and continues after browser closure.
- Workboard issue, Harness run and produced artifact are corresponding authoritative records; independently authorized reviewer observes actual evidence and records one exact outcome.
- A reconnects to the same task/result. A supported delivery positive control yields exactly one authorized notice and receipt; an independent ambiguous delivery stays unknown without silent replay. B cannot read or receive foreign task, evidence or notification.
- Optional Manager status matches actual run stage, source and check timestamp, distinguishes stale/unavailable, and is not required for task continuation. Team/PG and remote/device lanes only count if independently executed and qualified.
- Actual positive and negative observations must belong to this exact build/roles/fixture/backend; blocked support is not a pass.

### Fail criteria

- Browser closure silently cancels/duplicates work, artifact or reviewer result is fabricated, wrong issue/result or foreign recipient receives evidence, or unknown delivery is retried silently.
- Hidden required PostgreSQL/Manager, claimed team/PG or status support without corresponding actual proof, or stale/inaccurate progress presented as current.
- Any real unintended effect, secret disclosure, foreign data or unsupported authority expansion.

### Blocked criteria

- An actual supported product, backend, durable continuation path, independent reviewer, authorized notification fixture or cross-product integration is not yet available. Record each missing surface and exact release/source/OS/backend, and keep separately testable baseline lanes running.

### Evidence

- Exact installed artifacts/builds and backend/schema, task/work item/run/grant IDs, initial and reopened browser state/screenshots, worker process/receipt and actual artifact digest, Workboard evidence and reviewer readback, controlled notification recipient/counter/status, optional Manager stage and check timestamp, B's denied access/own positive control, restart and no duplicate count.
- Record timestamped expected versus observed results and independent readback; include only sanitized fixture markers and evidence links, never real credentials, recipient details or private transcripts.

### Cleanup

- Stop/dispose only approved test instances, workers, credentials and fixture state after preserving redacted evidence. Keep unknown delivery/effect records for reconciliation; no real external recipient or production work is modified.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
