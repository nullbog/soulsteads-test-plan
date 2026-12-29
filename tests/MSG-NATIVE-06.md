---
type: "Soulsteads Test Case"
title: "MSG-NATIVE-06: Correct an active native turn from Workspace"
description: "Executable Soulsteads test case MSG-NATIVE-06."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-NATIVE-06"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 252
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness"]
x-soulsteads-role: "Enrolled owner, local fixture operator and independent reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "owner-session", "steering-capability", "held-turn", "independent-effect-counter"], "required_roles": ["owner", "operator", "reviewer"], "required_build_keys": ["messaging", "harness", "model-runtime"]}
x-soulsteads-variants: ["linux", "macos"]
---

# MSG-NATIVE-06: Correct an active native turn from Workspace

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Send a scoped correction to an active native Harness turn without starting a second turn or authorizing a pending file request.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner, local fixture operator and independent reviewer.

**Human gate:** true (review any exact file request independently of the correction).

**Automation class:** browser

**Severity:** P1

**Variants:** linux, macos

### Preconditions / fixtures

- Use an enrolled direct Workspace and compatible native Harness profile that advertises steering, with an approved local model and private disposable state. Prepare a controlled relay or ACP fixture to hold a specific active turn and independent counters for requests, approvals and effects; record actual-model and fixture observations separately.
- Prepare two separate conversations, a bounded synthetic correction and a harmless file proposal held for review. Do not contact external providers or place real file data in the model input.

### Steps

1. Start one native turn and hold it at a controlled boundary. Verify the correction form or `/steer` entry is available only for the selected active supported turn.
2. Submit one correction and inspect the receipt, correction ID, active conversation and ordinary prompt counter. Verify the UI's reported state before the model resumes.
3. While an exact file proposal is pending, inspect its preview and queue a correction that changes the desired action. Deny the original proposal, then allow the active run to reach a later eligible boundary.
4. Compare the follow-up journal or controlled provider input and actual file effects. Check whether the correction was injected, remained undelivered or could not be confirmed, and compare that to the UI receipt.
5. Submit a blank, oversized or invalid correction and attempt one on a different, completed, cancelled or unsupported turn. Exercise a lost acknowledgement without automatically resending.
6. Restart or reopen the conversation and inspect the retained transcript and actual outcome. Repeat a bounded real-model turn on the selected OS and record its result separately from the controlled protocol fixture.

### Expected results

1. The control is tied to the selected active eligible Harness turn and is unavailable when the session is inactive, unsupported, cancelled or not safely readable.
2. An accepted correction reports **queued** with its ID and explicitly does not claim it was applied. It does not dispatch an extra ordinary prompt or modify another conversation.
3. A correction does not change or approve the already pending tool request. Denial keeps that operation from running; any later operation needs its own exact review.
4. A queued receipt is distinguished from later evidence of injection or nondelivery. Actual effects and follow-up state match the independently observed run; no reply or UI receipt alone proves application.
5. Invalid, stale, cross-conversation and unsupported submissions do not enter another run. An unconfirmed response is shown honestly and is not retried automatically.
6. The same history and documented outcome remain visible without inventing a correction after restart. The real-model turn and deterministic timing controls have separate evidence.

### Negative / recovery cases

- Check the 8 KiB UTF-8 limit and unsupported control characters. If the turn settles before confirmation, inspect the current turn and journal before deciding whether to submit a new instruction.

### Pass criteria

- Scope, queued-versus-applied distinction, pending approval boundary, invalid controls and actual outcome are independently verified.

### Fail criteria

- A correction reaches the wrong turn, queued is represented as applied, an existing request is silently approved or changed, or an unconfirmed correction is automatically replayed.

### Blocked criteria

- The selected OS, exact compatible builds, supported steering capability, isolated held turn, real local model or required reviewer is unavailable.

### Evidence

- Build, OS and model identity, redacted turn and correction IDs, UI receipt, follow-up observation, request counters and file digests; no raw correction, private path or credential.

### Cleanup

- Stop only the test turns and relay, revoke disposable access and remove their isolated state after evidence is saved.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
