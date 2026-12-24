---
type: "Soulsteads Test Case"
title: "REL-01: Service down and stale state"
description: "Executable Soulsteads test case REL-01."
tags: ["soulsteads", "test-case", "14-reliability-and-recovery", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "REL-01"
x-soulsteads-source: "journeys/14-reliability-and-recovery.md"
x-soulsteads-phase: "14-reliability-and-recovery"
x-soulsteads-order: 72
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# REL-01: Service down and stale state

Source: [journeys/14-reliability-and-recovery.md](../journeys/14-reliability-and-recovery.md)

**User job:** Know what is broken and what is safe

### Steps

1. Stop Workboard/Forge/Gateway/Router during journey
2. Refresh Manager/native apps
3. Restore service

### Pass criteria

- Stale/disconnected labeled
- Recovery resumes without duplicate effect

### Fail criteria

- Stale data looks fresh or retry duplicates action

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
