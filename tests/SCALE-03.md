---
type: "Soulsteads Test Case"
title: "SCALE-03: Concurrent editors/agents"
description: "Executable Soulsteads test case SCALE-03."
tags: ["soulsteads", "test-case", "15-scale-and-concurrency", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SCALE-03"
x-soulsteads-source: "journeys/15-scale-and-concurrency.md"
x-soulsteads-phase: "15-scale-and-concurrency"
x-soulsteads-order: 78
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["SCALE-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SCALE-03: Concurrent editors/agents

Source: [journeys/15-scale-and-concurrency.md](../journeys/15-scale-and-concurrency.md)

Depends on: [SCALE-02](SCALE-02.md)

**User job:** Avoid lost updates

### Steps

1. Edit same issue/policy/skill concurrently
2. Submit conflicting changes

### Pass criteria

- Conflict detected with recovery

### Fail criteria

- Silent overwrite

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
