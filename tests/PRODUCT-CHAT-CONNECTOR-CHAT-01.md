---
type: "Soulsteads Test Case"
title: "PRODUCT-CHAT-CONNECTOR-CHAT-01: Chat Connector fixture scenarios"
description: "Executable Soulsteads test case PRODUCT-CHAT-CONNECTOR-CHAT-01."
tags: ["soulsteads", "test-case", "chat-connector", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-CHAT-CONNECTOR-CHAT-01"
x-soulsteads-source: "products/chat-connector.md"
x-soulsteads-phase: "chat-connector"
x-soulsteads-order: 183
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-CHAT-CONNECTOR-CHAT-01: Chat Connector fixture scenarios

Source: [products/chat-connector.md](../products/chat-connector.md)

**Related journey:** [CHAT-01](../tests/CHAT-01.md) (same user capability, independently scoped product check).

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
