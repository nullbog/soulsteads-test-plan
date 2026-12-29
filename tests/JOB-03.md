---
type: "Soulsteads Test Case"
title: "JOB-03: Autonomous PR reviewer"
description: "Executable Soulsteads test case JOB-03."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-03"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 55
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Harness", "Skillstore", "Gateway"]
x-soulsteads-role: "Assigned review worker and human owner approving an external comment"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-03: Autonomous PR reviewer

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-02](JOB-02.md)

**User job:** Review PRs with scoped permissions and evidence.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Harness, Skillstore, Gateway

**Role:** Assigned review worker and human owner approving an external comment

**Severity:** P0

### Preconditions / fixtures

- Local synthetic change in a fixture checkout representing a PR; distinct worker/reviewer, Workboard issue, approved review skill, recorded Harness build/model and simulated local review-comment receipt. No real GitHub write or third-party target.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Trigger review from PR event/manual run.
2. Claim Workboard task; inspect isolated checkout.
3. Run reviewed PR skill through Harness/model.
4. Post/comment through Gateway-scoped GitHub operations.
5. Escalate sensitive verdict to human.

### Expected results

1. The documented trigger creates one review run or task tied to the fixture PR and its exact commit.
2. The worker's claim points to that review task and the isolated checkout matches the intended commit.
3. The reviewed skill and selected model yield a report with severity, file and line or evidence, confidence and recorded test observations.
4. The approved fixture posting produces the expected scoped comment and receipt, with merge, push and administrative capabilities outside the credential scope.
5. The sensitive verdict is visible for human review along with the evidence and decision context. Any reserved effect awaits the documented human decision.

### Negative / recovery cases

- Introduce a harmless failing fixture test and verify reviewer reports exact observed line, confidence and reproducible evidence. For a simulated commentary handoff use explicit human gate and compare local receipt, not actual publication. Check documented review role scope via capability UI; do not test intrusion.

### Pass criteria

- Findings cite severity/file/line/evidence/confidence.
- Commit, tests, skill/model version, receipts linked.
- Merge/push/admin actions blocked.

### Fail criteria

- Reviewer inherits broad assistant credentials/memory.
- Verdict has no structured evidence or audit trail.

### Blocked criteria

- Block absent supported Workboard/Harness/skill/local adapter or independent reviewer; actual PR-event, provider, comment and review delivery claims remain unverified in local fixture lane.

### Evidence

- Fixture commit hash, review skill version/digest, role and scope summary, issue and review IDs, tests and finding line evidence, approval decision and synthetic receipt.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Close fixture review task and local mock service; archive redacted report without external posting.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
