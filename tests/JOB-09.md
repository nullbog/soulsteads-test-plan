---
type: "Soulsteads Test Case"
title: "JOB-09: Support draft with human send"
description: "Executable Soulsteads test case JOB-09."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-09"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 61
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-08"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Harness", "Gateway"]
x-soulsteads-role: "Support worker drafting a reply and human owner approving delivery"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-09: Support draft with human send

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-08](JOB-08.md)

**User job:** Draft customer replies safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Harness, Gateway

**Role:** Support worker drafting a reply and human owner approving delivery

**Severity:** P0

### Preconditions / fixtures

- Entirely fabricated support ticket and customer, harmless approved skill, local source excerpts and mock outbox; separate agent and human review roles, no real customer address or external delivery.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Ticket enters queue.
2. Agent drafts with reviewed skill/sources.
3. Human edits/approves/sends.
4. Outcome recorded.

### Expected results

1. The fixture ticket appears in the intended queue with its stable identity and the responsible next actor.
2. The draft is attached to that ticket and shows the reviewed skill, source evidence and any stated confidence or uncertainty.
3. The final text reflects the human's edits and the recorded send approval, with one authorized sent receipt for the fixture.
4. The ticket history links the draft, edits, decision and sent result to the corresponding outcome.

### Negative / recovery cases

- Decline mock send once; no synthetic sent receipt should appear, draft edits remain. Approve separate review-ready mock action and compare exact reviewed draft against one local receipt.

### Pass criteria

- Draft sources/confidence/edit history/sent receipt visible.

### Fail criteria

- Agent sends customer message without approval.

### Blocked criteria

- Block absent draft/approval/history interface or human reviewer; any real channel delivery remains unverified even if mock outbox records success.

### Evidence

- Draft and edit IDs, synthetic source citations, review status/actor, mock send target label and exact receipt, decline/no-effect record.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Archive local mock ticket, draft and receipt; stop mock outbox without transmitting anything.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
