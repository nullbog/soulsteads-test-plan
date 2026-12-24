---
type: "Soulsteads Test Case"
title: "REL-02: Model/tool failure"
description: "Executable Soulsteads test case REL-02."
tags: ["soulsteads", "test-case", "14-reliability-and-recovery", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "REL-02"
x-soulsteads-source: "journeys/14-reliability-and-recovery.md"
x-soulsteads-phase: "14-reliability-and-recovery"
x-soulsteads-order: 73
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["REL-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# REL-02: Model/tool failure

Source: [journeys/14-reliability-and-recovery.md](../journeys/14-reliability-and-recovery.md)

Depends on: [REL-01](REL-01.md)

**User job:** Recover from model timeout/tool error

### Steps

1. Use mock model timeout/error/tool failure
2. Retry/resume/cancel
3. Inspect session/board evidence

### Pass criteria

- Failure owner/next step clear
- Partial work preserved

### Fail criteria

- Silent hang or lost evidence

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
