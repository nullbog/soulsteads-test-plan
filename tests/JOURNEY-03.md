---
type: "Soulsteads Test Case"
title: "JOURNEY-03: Scheduled readiness with approval"
description: "Executable Soulsteads test case JOURNEY-03."
tags: ["soulsteads", "test-case", "06-scheduled-readiness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOURNEY-03"
x-soulsteads-source: "journeys/06-scheduled-readiness.md"
x-soulsteads-phase: "06-scheduled-readiness"
x-soulsteads-order: 27
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["FORGE-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Forge", "Gateway", "Workboard"]
x-soulsteads-role: "Schedule operator, approval owner and issue evidence reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOURNEY-03: Scheduled readiness with approval

Source: [journeys/06-scheduled-readiness.md](../journeys/06-scheduled-readiness.md)

Depends on: [FORGE-03](FORGE-03.md)

**User job:** Run scheduled readiness with approval and evidence.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Forge, Gateway, Workboard

**Role:** Schedule operator, approval owner and issue evidence reviewer

**Severity:** P0

### Preconditions / fixtures

- Actual Forge and dedicated PostgreSQL fixture, Workboard issue, Gateway local benign read-only mock service and human approver, recorded schedule/timezone; no real external request.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Forge schedule triggers readiness workflow.
2. Workflow needs Gateway external read.
3. Operator approves exact request.
4. Forge run completes.
5. Workboard evidence/issue updated.

### Expected results

1. The schedule starts one readiness run with a recorded trigger time and execution ID.
2. The same run shows it is waiting for the scoped Gateway read, with the pending request identifiable.
3. The operator's consent records the exact fixture action and links the resulting decision to the request ID.
4. The Forge run resumes and completes with output or evidence that reflects the approved read.
5. The Workboard issue shows the corresponding run evidence, and its time and result agree with the Forge and Gateway records.

### Negative / recovery cases

- Decline a synthetic pending request on an independent fixture run and verify no local receipt and visible incomplete outcome. Approve a separate exact harmless mock read and observe report and Workboard evidence correlate; retain original denial.

### Pass criteria

- Forge run, Gateway audit, Workboard evidence agree on time/result.

### Fail criteria

- Schedule/run/approval states require manual reconciliation.

### Blocked criteria

- Block missing schedule/database, supported approval or issue link, or operator consent; never equate mock response with real external success.

### Evidence

- Schedule/due time, run/step IDs, synthetic request and approval receipt, report digest, actual issue evidence, timestamps and denied control.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Pause fixture schedule and stop mock service, preserve original run/denial/evidence, clean disposable database only.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
