---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-11: Workboard UI: issue to reviewed completion"
description: "Executable Soulsteads test case UI-ACCEPT-11."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-11"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 225
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Workboard", "optional Harness worker"]
x-soulsteads-role: "Owner, worker, independent reviewer and read-only observer using separate test identities."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-11: Workboard UI: issue to reviewed completion

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Give a worker a specific task, review evidence, and know whether the job is done.

**Products:** Workboard, optional Harness worker

**Role:** Owner, worker, independent reviewer and read-only observer using separate test identities.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Actual board with empty state, documented account/token setup, separate test roles; fixture issue “Write a 3-line release checklist” and evidence text file. No repository writes.

### Steps

1. Open empty board as owner, identify create issue action; create issue with title, description, acceptance, assignee/ownership and due/dependency where supported. Verify exact issue ID and board entry.
2. Sign in as worker using supported role surface, open assigned issue, claim/start if supported and add progress. Observe current owner/status on owner view.
3. Submit actual small report evidence with expected criteria; if UI needs a required evidence field, leave it empty once to confirm field-level recovery, then complete it without losing other fields.
4. Sign in independently as reviewer; inspect issue, evidence and criteria, request a harmless revision then approve corrected report. If approval and Done are separate steps, perform and verify each explicitly.
5. Refresh all roles and reopen direct issue link; check history/next actor and final status agree. Restart service with same database and verify issue/evidence remain.
6. Repeat main decisions on mobile and keyboard, using filter/no-match and long title to verify board layout.


### Expected results

1. The created issue has the recorded ID, supported fields and matching board entry.
2. The worker’s supported claim/progress is reflected in the owner’s view with correct actor and state.
3. Required evidence validation preserves the remaining input; valid report evidence is actually submitted.
4. An independent reviewer can inspect criteria and evidence, request revision and approve the corrected report; Done is separately verified where required.
5. All role views and the direct link agree on history, next actor and final state; restart retains issue and evidence.
6. Mobile and keyboard decisions, filtering and long-title layout remain usable without duplicate creation.

### Negative / recovery cases

- Observer can inspect only documented visibility and cannot perform normal owner actions. Use sanctioned roles, not technical bypasses.
- If agent registration/claim currently requires CLI, show actual documented handoff; target UI-first gap remains.

### Pass criteria

- One durable issue with explicit ownership and acceptance; worker and reviewer can finish reviewed task via visible supported steps.
- Approval vs Done is transparent; evidence/criteria/history and restart persistence agree.
- Invalid evidence preserves draft, no accidental duplicate issue; mobile actions usable.

### Fail criteria

- Missing next actor, evidence submission silent failure, approval wrongly means Done, inconsistent status, duplicate issue, unreviewed completion, lost evidence or hidden mobile control.

### Blocked criteria

- No supported named-human/agent roles or actual board runtime; record exact role and fixture prerequisite.

### Evidence

- Issue ID, role-labeled screenshots before/claim/revision/review/Done, evidence digest, reload/restart state and mobile result.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Archive disposable issue after proof; keep report and test records until review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
