---
type: "Soulsteads Test Case"
title: "MSG-SLACK-01: Enable Slack native model menus through normal Workspace settings"
description: "Executable Soulsteads test case MSG-SLACK-01."
tags: ["soulsteads", "test-case", "37-scoped-chat-and-harness-work", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-SLACK-01"
x-soulsteads-source: "journeys/37-scoped-chat-and-harness-work.md"
x-soulsteads-phase: "37-scoped-chat-and-harness-work"
x-soulsteads-order: 294
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector", "Harness"]
x-soulsteads-role: "Enrolled owner, scoped fixture requester and independent reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["enrolled-owner-browser", "verified-synthetic-provider-scopes", "approved-local-model-route", "independent-session-and-approval-counters"], "required_roles": ["owner", "operator", "reviewer"], "required_build_keys": ["messaging", "chat-connector", "harness", "model-runtime", "browser"], "variant_model": {"qwen38": "qwen38"}}
x-soulsteads-variants: ["qwen38"]
---

# MSG-SLACK-01: Enable Slack native model menus through normal Workspace settings

Source: [journeys/37-scoped-chat-and-harness-work.md](../journeys/37-scoped-chat-and-harness-work.md)

**User job:** Turn on private Slack menus from existing settings and verify that a native choice governs the intended conversation.

**Products:** Agent Messaging, Chat Connector, Harness

**Role:** Enrolled owner, scoped fixture requester and independent reviewer.

**Human gate:** true (approve the exact disposable local model route before inference).

**Automation class:** browser

**Severity:** P1

**Variants:** qwen38

### Preconditions / fixtures

- Use an enrolled owner, synthetic Slack Socket Mode app, verified installation, explicit `C` channel allowlist, isolated threads, and one inactive scope. Approve one loopback local tool-capable model endpoint and an exact Harness binary. Record served model, configured choices and invocation budget.
- Use real Chromium for settings and an instrumented synthetic Slack API for wire and inference. Prepare an addressed fallback path, one fixture file allowed for read and one separate denied read. Keep a stale browser and a legacy access-key context.

### Steps

1. Open ordinary **Configuration → Configure Slack → Advanced**, read the current state of **Private thread menus and commands**, enable it, save and reopen settings. Attempt the same update from the stale or legacy context.
2. Restart the service and compare the reviewed `slack.nativeModels` field and exact thread-isolation/channel settings with the pre-save state. In a permitted active thread open the native model picker and compare its options with the live Harness session advertisement.
3. Choose one allowed model, read the selection back privately and run one harmless fixture turn that requests the expected read and a separate denied operation. Capture provider and approval counts and confirm the sibling thread remains on its prior model. Repeat the authorized local fixture through `cargo test --locked --test wire_api_replay --test discord_native_model native_harness -- --ignored --nocapture` in Messaging to record the two synthetic transports separately.
4. Switch through an approved stand-in backend and back in a disposable thread. Check same-session readback, one original transcript marker and one approved tool-result marker at the real model request boundary.
5. Disable the option through the same owner panel and restart. Verify old controls cannot mutate a session, an empty thread cannot start one, and the addressed text fallback still obeys access rules.

### Expected results

1. The owner can change the native option after enrollment without replacing the connector. Stale or legacy changes cannot overwrite the saved setting and the browser response identifies the result.
2. The exact opt-in persists across restart with original channel and isolation settings intact. Only a verified installation in a permitted active thread shows the private advertised choices. Opening the picker causes zero model calls.
3. The selected model is confirmed for the original session. The real approved local model receives the subsequent fixture turn and one allowed read result, while the denied operation stays denied. The other conversation’s binding and settings remain unchanged. The separate Discord run reports its own binding, approvals and provider evidence.
4. The restored Harness binding uses its original session and the expected prior evidence appears in the new model request. A backend switch is recorded separately from a model choice, and no old mutation is replayed.
5. Disabling removes native menus from the eligible fixture. Old, unverified, empty and unsupported scopes cannot apply a setting. The addressed text fallback still functions for its permitted scope.

### Negative / recovery cases

- Record browser enrollment and PATCH, synthetic Slack delivery and live local inference as separate observations. An unavailable model blocks the inference steps even if the UI and wire fixtures pass.

### Pass criteria

- Ordinary settings save and enforce access, verified native controls keep exact scope, and the reported model choice is confirmed by the authorized real local turn.

### Fail criteria

- A browser save registers provider commands, a native menu targets an inactive or different thread, a selection is presented as successful without backend evidence, or a separate approval is bypassed.

### Blocked criteria

- The approved model route, owner browser, real Harness binary, verified synthetic app or exact request counters are missing.

### Evidence

- Browser setting readback, connector and Harness builds, model ID and private route approval reference, masked scope and action counts, recorded setting confirmation and prior-session markers. Slack transport remains synthetic.

### Cleanup

- Close the owner contexts and stop only the disposable Messaging, Slack fixture and local test adapter. Remove private test config and state after preserving sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
