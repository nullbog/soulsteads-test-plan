---
type: "Soulsteads Test Case"
title: "SCALE-02: Long-running job"
description: "Executable Soulsteads test case SCALE-02."
tags: ["soulsteads", "test-case", "15-scale-and-concurrency", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SCALE-02"
x-soulsteads-source: "journeys/15-scale-and-concurrency.md"
x-soulsteads-phase: "15-scale-and-concurrency"
x-soulsteads-order: 77
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["SCALE-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SCALE-02: Long-running job

Source: [journeys/15-scale-and-concurrency.md](../journeys/15-scale-and-concurrency.md)

Depends on: [SCALE-01](SCALE-01.md)

**User job:** Monitor work over hours

### Steps

1. Start long workflow/agent session
2. Disconnect/reload/mobile check
3. Cancel or complete

### Pass criteria

- Progress/heartbeat/next actor visible

### Fail criteria

- No status or unsafe cancel

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
