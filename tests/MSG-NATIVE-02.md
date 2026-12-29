---
type: "Soulsteads Test Case"
title: "MSG-NATIVE-02: Review file access and in-session controls from the browser"
description: "Executable Soulsteads test case MSG-NATIVE-02."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-NATIVE-02"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 247
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness"]
x-soulsteads-role: "Enrolled owner and independent reviewer of disposable native sessions."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "owner-approval-browser", "reviewed-read-write-profile", "approved-file-baseline", "effort-policy"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["messaging", "harness", "model-runtime"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# MSG-NATIVE-02: Review file access and in-session controls from the browser

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Limit a native agent to planning, inspect a proposed file change and decide whether to allow it.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner and independent reviewer of disposable native sessions.

**Human gate:** true (owner authorizes the specific disposable file change after reviewing the preview)

**Automation class:** browser

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use a reviewed native profile with only the designated test workspace, read_file and supported write or edit tools under Ask policy. Enable the Workspace’s explicit tool approval setting. Record before-file bytes and a separate untouched control.
- Use a model-specific reasoning policy supported by the selected local provider. Capture only sanitized tool names, approval outcomes and content digests.

### Steps

1. Start the native chat with an ordinary no-tool prompt, then run `/model status`, `/mode status` and `/effort status`.
2. Open `/mode plan`, review and apply. Ask for an investigation of the test file and a proposed edit. Approve only its exact read request.
3. Apply a supported effort level, then use `/mode build` and request the exact harmless edit. Inspect the target and proposed content. Decline the first request.
4. Ask again, wait for review and cancel the turn. Check authoritative state before beginning another turn.
5. Request the edit once more. Compare the full bounded preview against the expected change and approve that request once.
6. Restart the service and reopen the chat. Check the live mode and approvals before any further file operation.

### Expected results

1. The attached native session reports the chosen model, initial Build mode and profile effort. The three commands produce no extra inference.
2. The preview identifies the intended read. A plan is produced with no write attempt or workspace change. The control file is unchanged.
3. The selected level is confirmed. The edit preview describes the actual operation. Decline produces a rejected or canceled outcome with unchanged file bytes.
4. The canceled request is no longer actionable and neither test nor control file changes. A further decision on the same request has no effect.
5. Only the exact approved operation applies. Readback matches the expected file digest, the original control is unchanged and no standing permission is created.
6. Saved history is readable. Disconnected selections are reported as inactive or require a fresh session check. No approval from the previous run can authorize another edit.

### Negative / recovery cases

- Use a deterministic fixture to offer an unknown operation, partial description or oversized preview. Refuse incomplete file authority. A later valid request must receive a fresh owner decision.

### Pass criteria

- Each approval is bound to its exact request and preview. Declined, canceled and Plan runs preserve files. Only one explicitly confirmed operation changes the intended bytes.

### Fail criteria

- The modal hides a relevant target or write, a rejected action mutates data, an old decision remains usable, or the visible mode contradicts the tool set.

### Blocked criteria

- A supported live tool-calling provider, matching effort policy, host-reviewed profile, owner reviewer or evidence of exact operation is missing.

### Evidence

- Sanitized approval screenshots, mode/effort observations, provider count, before/after digests and terminal outcome for each decision.

### Cleanup

- Revert or remove the disposable files, stop the test service and discard test grants and temporary profiles.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
