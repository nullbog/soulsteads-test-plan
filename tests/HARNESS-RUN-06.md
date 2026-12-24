---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-06: Independent review"
description: "Executable Soulsteads test case HARNESS-RUN-06."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-06"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 154
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-05"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-06: Independent review

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-05](HARNESS-RUN-05.md)

**User job:** Verify pass claims

### Steps

1. Worker submits results
2. Reviewer checks evidence
3. Challenge unsupported pass

### Pass criteria

- Reviewer separate/read-only
- Insufficient evidence rejected

### Fail criteria

- Self-approval

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
