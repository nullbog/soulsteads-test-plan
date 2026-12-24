---
type: "Soulsteads Test Case"
title: "PRODUCT-MESSAGING-MSG-03: Connector configuration"
description: "Executable Soulsteads test case PRODUCT-MESSAGING-MSG-03."
tags: ["soulsteads", "test-case", "messaging", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MESSAGING-MSG-03"
x-soulsteads-source: "products/messaging.md"
x-soulsteads-phase: "messaging"
x-soulsteads-order: 202
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-MESSAGING-MSG-02"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MESSAGING-MSG-03: Connector configuration

Source: [products/messaging.md](../products/messaging.md)

Depends on: [PRODUCT-MESSAGING-MSG-02](PRODUCT-MESSAGING-MSG-02.md)

**Related journey:** [MSG-03](../tests/MSG-03.md) (same user capability, independently scoped product check).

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
