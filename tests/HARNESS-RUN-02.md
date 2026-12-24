---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-02: Scoped Harness profiles"
description: "Executable Soulsteads test case HARNESS-RUN-02."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-02"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 150
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-02: Scoped Harness profiles

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-01](HARNESS-RUN-01.md)

**User job:** Run agents safely

### Steps

1. Create coordinator/worker/browser/reviewer configs
2. Inspect capabilities
3. Attempt forbidden tool/credential access

### Pass criteria

- Least privilege
- Reviewer read-only

### Fail criteria

- Broad shell/credentials

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
