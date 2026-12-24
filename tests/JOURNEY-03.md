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
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["FORGE-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOURNEY-03: Scheduled readiness with approval

Source: [journeys/06-scheduled-readiness.md](../journeys/06-scheduled-readiness.md)

Depends on: [FORGE-03](FORGE-03.md)

**User job:** Run scheduled readiness with approval and evidence.

### Steps

1. Forge schedule triggers readiness workflow.
2. Workflow needs Gateway external read.
3. Operator approves exact request.
4. Forge run completes.
5. Workboard evidence/issue updated.

### Pass criteria

- Forge run, Gateway audit, Workboard evidence agree on time/result.

### Fail criteria

- Schedule/run/approval states require manual reconciliation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
