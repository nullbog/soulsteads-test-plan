---
type: "Soulsteads Test Case"
title: "WEB-01: Five-second category test"
description: "Executable Soulsteads test case WEB-01."
tags: ["soulsteads", "test-case", "discovery", "static"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "WEB-01"
x-soulsteads-source: "journeys/01-discovery-and-first-entry.md"
x-soulsteads-phase: "discovery"
x-soulsteads-order: 1
x-soulsteads-automation-class: "static"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["url", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# WEB-01: Five-second category test

Source: [journeys/01-discovery-and-first-entry.md](../journeys/01-discovery-and-first-entry.md)

**User job:** A team lead decides whether Soulsteads fits their problem.

### Steps

1. Open production website.
2. Read hero only for five seconds.
3. Say what Soulsteads is, who it is for, and first click.

### Pass criteria

- Answer includes team/shared agent work, not only personal assistant.
- First click leads to Messaging, Workboard, or another runnable wedge.

### Fail criteria

- User thinks it is only a chatbot, model host, or machine monitor.
- Hero leads to architecture before a job.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
