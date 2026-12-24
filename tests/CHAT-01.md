---
type: "Soulsteads Test Case"
title: "CHAT-01: Chat Connector fixture scenarios"
description: "Executable Soulsteads test case CHAT-01."
tags: ["soulsteads", "test-case", "03-talk-to-an-agent", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CHAT-01"
x-soulsteads-source: "journeys/03-talk-to-an-agent.md"
x-soulsteads-phase: "03-talk-to-an-agent"
x-soulsteads-order: 11
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MSG-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CHAT-01: Chat Connector fixture scenarios

Source: [journeys/03-talk-to-an-agent.md](../journeys/03-talk-to-an-agent.md)

Depends on: [MSG-03](MSG-03.md)

**User job:** Developer verifies chat provider behavior.

### Steps

1. Open fixture.
2. Send message.
3. Run Formatting, Parallel tools, Failed tool, Long streaming,
   Agent RPC error, Agent disconnect.
4. Attach file within and over limit.
5. Clear transcript and repeat on mobile.

### Pass criteria

- Fixture labels itself local/deterministic/test bench.
- Each scenario result and transcript state clear.
- Composer remains reachable.

### Fail criteria

- Fixture looks like deployable product.
- Transcript accumulation hides composer/result.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
