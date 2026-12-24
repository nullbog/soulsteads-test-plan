---
type: "Product Test Surface"
title: "Chat Connector"
description: "Soulsteads test plan concept: Chat Connector."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/chat-connector.md"
---

# Chat Connector

Developer library/fixture for chat providers.



## PRODUCT-CHAT-CONNECTOR-CHAT-01: Chat Connector fixture scenarios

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
