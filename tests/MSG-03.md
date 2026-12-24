---
type: "Soulsteads Test Case"
title: "MSG-03: Connector configuration"
description: "Executable Soulsteads test case MSG-03."
tags: ["soulsteads", "test-case", "03-talk-to-an-agent", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MSG-03"
x-soulsteads-source: "journeys/03-talk-to-an-agent.md"
x-soulsteads-phase: "03-talk-to-an-agent"
x-soulsteads-order: 10
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MSG-02"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MSG-03: Connector configuration

Source: [journeys/03-talk-to-an-agent.md](../journeys/03-talk-to-an-agent.md)

Depends on: [MSG-02](MSG-02.md)

**User job:** Connect Telegram/Slack/Discord/Matrix/Mattermost/WhatsApp/web.

### Steps

1. Open Configuration.
2. Inspect each connector state.
3. Start setup for one connector.
4. Change backend/model defaults and save.

### Pass criteria

- Needs setup/off/built-in states are clear.
- Configure buttons have contextual accessible names.
- Save result and active backend are visible.

### Fail criteria

- Duplicate Configure/Save labels with no context.
- Saved backend differs from chat header without explanation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
