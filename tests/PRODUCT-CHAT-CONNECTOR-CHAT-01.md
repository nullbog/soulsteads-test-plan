---
type: "Soulsteads Test Case"
title: "PRODUCT-CHAT-CONNECTOR-CHAT-01: Chat Connector fixture scenarios"
description: "Executable Soulsteads test case PRODUCT-CHAT-CONNECTOR-CHAT-01."
tags: ["soulsteads", "test-case", "chat-connector", "cli"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-CHAT-CONNECTOR-CHAT-01"
x-soulsteads-source: "products/chat-connector.md"
x-soulsteads-phase: "chat-connector"
x-soulsteads-order: 183
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["terminal", "log", "observed-result"]
x-soulsteads-products: ["Chat Connector"]
x-soulsteads-role: "Developer or operator running the local connector fixture"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-CHAT-CONNECTOR-CHAT-01: Chat Connector fixture scenarios

Source: [products/chat-connector.md](../products/chat-connector.md)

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
