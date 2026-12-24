---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-05: Human gates and blocked prereqs"
description: "Executable Soulsteads test case HARNESS-RUN-05."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-05"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 153
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-04"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-05: Human gates and blocked prereqs

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-04](HARNESS-RUN-04.md)

**User job:** Stop where required

### Steps

1. Trigger install/external/chat/destructive gate
2. Remove Postgres/Podman/model prereq

### Pass criteria

- Human approval requested
- Blocked explicit

### Fail criteria

- Gate bypassed or blocked marked pass

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
