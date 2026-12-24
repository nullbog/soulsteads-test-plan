---
type: "Soulsteads Test Case"
title: "BOARD-02: Create actionable issue"
description: "Executable Soulsteads test case BOARD-02."
tags: ["soulsteads", "test-case", "04-shared-team-job", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "BOARD-02"
x-soulsteads-source: "journeys/04-shared-team-job.md"
x-soulsteads-phase: "04-shared-team-job"
x-soulsteads-order: 17
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["BOARD-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# BOARD-02: Create actionable issue

Source: [journeys/04-shared-team-job.md](../journeys/04-shared-team-job.md)

Depends on: [BOARD-01](BOARD-01.md)

**User job:** Give worker enough context to succeed.

### Steps

1. Create issue with title, description, acceptance criteria, assignee,
   sprint, priority, labels, estimate, parent.
2. Save and reopen.
3. Check card and detail.

### Pass criteria

- Core fields visible without opening More details.
- Criteria/assignee/sprint persist.
- Next actor clear.

### Fail criteria

- Acceptance criteria/assignee/sprint buried.
- Issue starts in unexpected state without explanation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
