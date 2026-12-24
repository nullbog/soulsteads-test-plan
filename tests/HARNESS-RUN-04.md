---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-04: Browser UI execution"
description: "Executable Soulsteads test case HARNESS-RUN-04."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-04"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 152
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-04: Browser UI execution

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-03](HARNESS-RUN-03.md)

**User job:** Drive live UIs

### Steps

1. Run Manager/Workboard/Messaging UI tests via browser operator
2. Capture screenshots/DOM/mobile

### Pass criteria

- Live UI evidence
- Accessibility checks

### Fail criteria

- Docs judged as UI

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
