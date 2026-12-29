---
type: "Soulsteads Test Case"
title: "JOB-11: Docs/dependency drift checker"
description: "Executable Soulsteads test case JOB-11."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-11"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 63
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-10"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Forge", "Workboard", "Harness", "Gateway"]
x-soulsteads-role: "Scheduled drift worker and independent patch reviewer"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-11: Docs/dependency drift checker

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-10](JOB-10.md)

**User job:** Detect drift and propose reviewed fix.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Forge, Workboard, Harness, Gateway

**Role:** Scheduled drift worker and independent patch reviewer

**Severity:** P1

### Preconditions / fixtures

- Local repository fixture containing intentional harmless docs/code version discrepancy, reviewed checker skill, isolated schedule, separate reviewer and mock PR/comment handoff. No external writes.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Scheduled checker compares docs/code/deps.
2. Creates issue with evidence.
3. Agent proposes patch; reviewer approves.
4. PR/comment through scoped Gateway.

### Expected results

1. The scheduled checker reports the known fixture drift with the compared source versions and file or dependency evidence.
2. The created issue links to the drift finding and gives a concrete criterion for the expected correction.
3. The proposed patch and test results address that criterion, and independent approval identifies the exact reviewed change.
4. The scoped publish operation produces one authorized result linked to the issue, change and evidence.

### Negative / recovery cases

- Use an unchanged fixture as negative control; verify checker does not invent drift. For detected mismatch, compare exact file and expected value, run local tests, retain reviewer-observed result. Decline mock publication to prove no effect.

### Pass criteria

- Drift evidence, tests, reviewer decision linked.

### Fail criteria

- Checker creates noise without evidence or owner.

### Blocked criteria

- Block absent schedule/reviewer/local test harness or unsupported linked issue; do not assert external PR or comment delivery from mock receipt.

### Evidence

- Fixture revisions, mismatch evidence, issue ID, local diff, actual tests, reviewer decision and mock handoff outcome.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Pause checker, close local issue and mock adapter, archive fixture diff without publishing.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
