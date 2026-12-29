---
type: "Product Test Surface"
title: "Chat Connector"
description: "Soulsteads test plan concept: Chat Connector."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/chat-connector.md"
---

# Chat Connector

The [GitHub release qualification](../tests/CHAT-PACKAGE-02.md) and [registry, documentation and Messaging consumer verification](../tests/CHAT-PACKAGE-03.md) are separate checks of distinct v0.3.0 archives.

Developer library/fixture for chat providers.



## PRODUCT-CHAT-CONNECTOR-CHAT-01: Chat Connector fixture scenarios

**Related journey:** [CHAT-01](../tests/CHAT-01.md) (same user capability, independently scoped product check).

**User job:** Developer verifies chat provider behavior.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Chat Connector

**Role:** Developer or operator running the local connector fixture

**Severity:** P1

### Preconditions / fixtures

- Actual Chat Connector documented local deterministic fixture, exact source/release SDK version and browser, benign synthetic message/file. No official client or provider credentials. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open fixture.
2. Send message.
3. Run Formatting, Parallel tools, Failed tool, Long streaming,
   Agent RPC error, Agent disconnect.
4. Attach file within and over limit.
5. Clear transcript and repeat on mobile.

### Expected results

1. The first screen identifies the local deterministic fixture and shows an enabled composer.
2. The fixture transcript displays the prompt and one corresponding reply for the ordinary message.
3. Formatting renders correctly, parallel tools show their separate outcomes, failed tools and RPC errors are identifiable, streaming finishes visibly, and disconnect shows the interrupted state.
4. The within-limit file appears as an attachment. The oversized file is refused with a limit message and is absent from the sent request.
5. Clearing produces an empty transcript, and the repeated mobile exchange reaches completion with the composer still visible.

### Negative / recovery cases

- Exercise documented error/disconnect scenario and safe within-limit/over-limit synthetic attachment, record user-facing result and restore fixture; unsupported commands visibly labeled.

### Pass criteria

- Fixture labels itself local/deterministic/test bench.
- Each scenario result and transcript state clear.
- Composer remains reachable.

### Fail criteria

- Fixture looks like deployable product.
- Transcript accumulation hides composer/result.

### Blocked criteria

- Fixture runner or local browser unavailable, unsupported scenario on selected build. Actual provider lane cannot pass on fixture proof.

### Evidence

- Scenario-by-scenario actual local transcript/UI capture, attachment sizes and response/status, viewport and error/recovery result.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Clear only local fixture transcript, remove synthetic attachments and close test runner.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
