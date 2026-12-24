---
type: "Soulsteads Test Case"
title: "BOARD-05: Board scale and mobile"
description: "Executable Soulsteads test case BOARD-05."
tags: ["soulsteads", "test-case", "04-shared-team-job", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "BOARD-05"
x-soulsteads-source: "journeys/04-shared-team-job.md"
x-soulsteads-phase: "04-shared-team-job"
x-soulsteads-order: 20
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["BOARD-04"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# BOARD-05: Board scale and mobile

Source: [journeys/04-shared-team-job.md](../journeys/04-shared-team-job.md)

Depends on: [BOARD-04](BOARD-04.md)

**User job:** Scan many issues and act from phone.

### Steps

1. Create issues in every status.
2. Filter by agent/type/sprint/open.
3. Jump to Done/In review.
4. Open issue detail on mobile.
5. Check last-synced time.

### Pass criteria

- Jump control visible desktop/mobile.
- Scroll affordance clear; document does not overflow.
- Time is local with timezone or relative age.

### Fail criteria

- Columns cut off with no affordance.
- UTC time makes fresh data look stale.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
