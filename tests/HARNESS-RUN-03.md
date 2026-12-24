---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-03: Per-test session evidence"
description: "Executable Soulsteads test case HARNESS-RUN-03."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-03"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 151
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-03: Per-test session evidence

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-02](HARNESS-RUN-02.md)

**User job:** Prove each result

### Steps

1. Run one static, CLI, API, browser test
2. Inspect session/evidence/result JSON

### Pass criteria

- Session/evidence/criteria linked

### Fail criteria

- Prose-only pass

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
