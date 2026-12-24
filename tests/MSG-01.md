---
type: "Soulsteads Test Case"
title: "MSG-01: First agent reply"
description: "Executable Soulsteads test case MSG-01."
tags: ["soulsteads", "test-case", "03-talk-to-an-agent", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MSG-01"
x-soulsteads-source: "journeys/03-talk-to-an-agent.md"
x-soulsteads-phase: "03-talk-to-an-agent"
x-soulsteads-order: 8
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MSG-01: First agent reply

Source: [journeys/03-talk-to-an-agent.md](../journeys/03-talk-to-an-agent.md)

**User job:** Talk to the team agent.

### Steps

1. Start Messaging Private Workspace with Harness backend.
2. Sign in.
3. Send: "Reply briefly and cite README.md if you read it."
4. Watch progress and completion.
5. Reload.

### Pass criteria

- Reply arrives; transcript persists.
- Agent name, backend, model/alias, workspace, tool state visible.
- Waiting status clears on completion.

### Fail criteria

- Agent labeled only local with no identity.
- Tool activity unavailable without explanation.
- Reload loses conversation/session unexpectedly.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
