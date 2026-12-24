---
type: "Soulsteads Test Case"
title: "HARNESS-01: Inspectable agent session"
description: "Executable Soulsteads test case HARNESS-01."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-01"
x-soulsteads-source: "journeys/03-talk-to-an-agent.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 13
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["ACP-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-01: Inspectable agent session

Source: [journeys/03-talk-to-an-agent.md](../journeys/03-talk-to-an-agent.md)

Depends on: [ACP-01](ACP-01.md)

**User job:** Run agent and review what happened.

### Steps

1. Configure Harness through Router alias.
2. Run one-shot task.
3. Open chat; use /help, /status, /session, /skill, /exit.
4. List sessions and open human summary.
5. Check goal status for goal and non-goal sessions.

### Pass criteria

- Summary shows agent, model, workspace, tools, status, usage.
- Capabilities has plain-language summary before JSON.
- Human error remains human with --human.

### Fail criteria

- First success is only large JSON.
- TUI/config entry point undiscoverable.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
