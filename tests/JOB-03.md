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
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-03: Autonomous PR reviewer

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-02](JOB-02.md)

**User job:** Review PRs with scoped permissions and evidence.

### Steps

1. Trigger review from PR event/manual run.
2. Claim Workboard task; inspect isolated checkout.
3. Run reviewed PR skill through Harness/model.
4. Post/comment through Gateway-scoped GitHub operations.
5. Escalate sensitive verdict to human.

### Pass criteria

- Findings cite severity/file/line/evidence/confidence.
- Commit, tests, skill/model version, receipts linked.
- Merge/push/admin actions blocked.

### Fail criteria

- Reviewer inherits broad assistant credentials/memory.
- Verdict has no structured evidence or audit trail.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
