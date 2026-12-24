---
type: "Soulsteads Test Case"
title: "ACP-01: ACP workspace boundary"
description: "Executable Soulsteads test case ACP-01."
tags: ["soulsteads", "test-case", "03-talk-to-an-agent", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ACP-01"
x-soulsteads-source: "journeys/03-talk-to-an-agent.md"
x-soulsteads-phase: "03-talk-to-an-agent"
x-soulsteads-order: 12
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["CHAT-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ACP-01: ACP workspace boundary

Source: [journeys/03-talk-to-an-agent.md](../journeys/03-talk-to-an-agent.md)

Depends on: [CHAT-01](CHAT-01.md)

**User job:** Developer connects editor/app to Harness.

### Steps

1. Run probe outside granted workspace.
2. Run probe inside workspace.
3. Ask question.
4. Deny permission; cancel a turn; try wrong executable.

### Pass criteria

- Outside-workspace error names cwd/grant fix.
- Inside probe/ask streams and completes.
- Permission denial/cancel states explicit.

### Fail criteria

- Error requires source-code knowledge.
- Env/secrets inherited unexpectedly.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
