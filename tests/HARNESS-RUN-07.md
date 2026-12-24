---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-07: Full report and known failures"
description: "Executable Soulsteads test case HARNESS-RUN-07."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-07"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 155
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-06"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-07: Full report and known failures

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-06](HARNESS-RUN-06.md)

**User job:** Decide release readiness

### Steps

1. Aggregate all batches
2. Compare known failures
3. Apply release gate

### Pass criteria

- Counts/severity/regressions clear
- Human items listed

### Fail criteria

- Skipped tests hidden

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
