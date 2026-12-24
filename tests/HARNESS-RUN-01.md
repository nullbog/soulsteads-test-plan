---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-01: Manifest completeness"
description: "Executable Soulsteads test case HARNESS-RUN-01."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-01"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 149
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-01: Manifest completeness

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

**User job:** Turn plan into executable tasks

### Steps

1. Build manifest
2. Compare count/IDs to test index
3. Check automation/human gates

### Pass criteria

- Every named test included
- Criteria preserved

### Fail criteria

- Missing/orphan tests

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
