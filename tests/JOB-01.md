---
type: "Soulsteads Test Case"
title: "JOB-01: Talk to coding agent from chat"
description: "Executable Soulsteads test case JOB-01."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-01"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 53
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-01: Talk to coding agent from chat

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

**User job:** Start with one agent and get a useful reply.

### Steps

1. Install Messaging wedge.
2. Connect existing agent/backend.
3. Sign in and send a file-aware prompt.
4. Reload, stop a long turn, handle approval if triggered.

### Pass criteria

- First reply with agent/backend/model/workspace/tool boundary visible.
- Transcript persists; waiting status clears.

### Fail criteria

- Agent identity is only `local`; approval absence unexplained.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
