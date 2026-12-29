---
type: "Soulsteads Test Case"
title: "MSG-NATIVE-03: Bridge local Mattermost events to a real native model"
description: "Executable Soulsteads test case MSG-NATIVE-03."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-NATIVE-03"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 244
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness", "Chat Connector"]
x-soulsteads-role: "Local fixture operator and independent reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "private-mattermost-fixture", "session-restart-counter"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["messaging", "harness", "model-runtime", "chat-connector"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# MSG-NATIVE-03: Bridge local Mattermost events to a real native model

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Continue a thread through Chat Connector and Messaging with the same native session after a service restart.

**Products:** Agent Messaging, Harness, Chat Connector

**Role:** Local fixture operator and independent reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Build Messaging and Harness and configure an authorized local Chat Completions model. Run from the Messaging checkout with the paths and model values supplied privately.
- The test uses a local Mattermost fixture. Do not connect a third-party account. Retain counts for the fixture transport and the real model separately.

### Steps

1. Run `python3 -B tests/mattermost-native-live.py --messaging "$MESSAGING" --harness "$HARNESS" --model-base-url "$MODEL_BASE" --model "$MODEL_ID"`.
2. Observe the rejected sender, wrong room, accepted first turn and duplicate event controls.
3. After consumer restart, observe the follow-up whose text omits the original marker.
4. Compare total replies and inference events after the second set of negative controls.

### Expected results

1. The temporary consumer connects to the local fixture, identifies its bot and routes only to the selected model server.
2. Only one prompt reaches the model. Exactly one reply in the allowed room contains the random marker.
3. The model request includes the earlier conversation. The second response contains the original marker in the same allowed conversation.
4. There are two genuine model calls and two fixture replies. No duplicate, wrong-room event or excluded sender results in an extra prompt or response.

### Negative / recovery cases

- Repeat with the local provider unavailable, check that a failed run cannot be recorded as a pass, then restore it and use a fresh isolated fixture.

### Pass criteria

- The controlled transport and actual provider jointly establish exact routing and native context continuity after restart.

### Fail criteria

- A prompt or reply is duplicated, the second request omits earlier context, the response lands in the wrong conversation or the run exits successfully without model evidence.

### Blocked criteria

- The selected live model, local transport fixture or one of the requested binaries cannot run.

### Evidence

- Sanitized fixture result, model and client revisions, per-event counts, session continuity and marker digest. Label the transport simulated.

### Cleanup

- Verify the fixture subprocesses and temporary storage are gone. Do not stop the shared authorized model server.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
