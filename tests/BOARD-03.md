---
type: "Soulsteads Test Case"
title: "BOARD-03: Claim, work, evidence, review, Done"
description: "Executable Soulsteads test case BOARD-03."
tags: ["soulsteads", "test-case", "04-shared-team-job", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "BOARD-03"
x-soulsteads-source: "journeys/04-shared-team-job.md"
x-soulsteads-phase: "04-shared-team-job"
x-soulsteads-order: 18
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["BOARD-02"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# BOARD-03: Claim, work, evidence, review, Done

Source: [journeys/04-shared-team-job.md](../journeys/04-shared-team-job.md)

Depends on: [BOARD-02](BOARD-02.md)

**User job:** Complete shared job with independent review.

### Steps

1. Owner moves issue to Ready.
2. Worker claims/starts.
3. Worker comments.
4. Worker submits evidence.
5. Reviewer requests changes.
6. Worker resubmits.
7. Reviewer approves.
8. Mark Done.

### Pass criteria

- Claim owner/lease expiry visible.
- Evidence and criteria shown together.
- Next actor updates at each step.
- Approved state shows primary Mark done.
- Done clears Needs attention/metrics and stale Mark done.

### Fail criteria

- No lease shown as confusing worker state.
- Approved issue still looks unfinished.
- Mark done remains after Done.
- Metrics count in-review/no-lease as agents at work.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
