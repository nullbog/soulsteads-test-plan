---
type: "Soulsteads Test Case"
title: "MSG-NATIVE-05: Manage reviewed native file tasks from normal settings"
description: "Executable Soulsteads test case MSG-NATIVE-05."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-NATIVE-05"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 251
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness"]
x-soulsteads-role: "Enrolled Workspace owner and independent reviewer of disposable file operations."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "owner-session", "generated-profile", "reviewed-file-baseline", "independent-tool-counter"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["messaging", "harness", "model-runtime"]}
x-soulsteads-variants: ["linux", "macos"]
---

# MSG-NATIVE-05: Manage reviewed native file tasks from normal settings

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Enable individually reviewed native file operations after first use, decide each request, and return to chat-only access without losing the existing conversation.

**Products:** Agent Messaging, Harness

**Role:** Enrolled Workspace owner and independent reviewer of disposable file operations.

**Human gate:** true (the owner reviews the destination, file access and each exact permitted operation).

**Automation class:** browser

**Severity:** P0

**Variants:** linux, macos

### Preconditions / fixtures

- Use the exact target builds on the selected supported OS, a completed owner-enrolled direct Workspace with an existing chat-only generated native Harness profile, its original transcript, an explicitly approved local model endpoint and private synthetic files. Keep a separate integration-key session and anonymous browser. Record the model and build identities, original profile, file digests and independent model/tool counters.
- Allow only the dedicated disposable files directory. Prepare a marker file, an absent output file, an editable file and an untouched control. Use the current `tests/fixtures/browser-native-harness-approvals.mjs` generated-profile lane as applicable; a scripted ACP fixture can test refusals but does not establish a real-model result.

### Steps

1. Sign in as owner in the ordinary chat and open **Configuration → Model and endpoint → Correct model or API key**. Inspect the current task access and cancel a draft change.
2. Select **Longer tasks with file review**. Attempt to save without the explicit file-review confirmation; switch away and back and inspect the confirmation. Submit unsupported tool or mode fields and an integration-key or anonymous save as separate negative controls.
3. Confirm the reviewed-file choice and the replacement/restart acknowledgement, then save. Inspect the staged profile, original chat and request counter; restart and explicitly start a new model chat.
4. In Plan, request a read of the marker and inspect the complete preview before approving once. In Build, deny a proposed write and cancel a separate pending write, then review and approve one exact write, one single edit and a two-fragment edit on the disposable files.
5. Verify the actual file bytes and independent tool records after each decision. Retry an already consumed decision and inspect the untouched control. Verify unavailable shell, plugin and MCP operations are not granted by this generated profile.
6. Return to ordinary Configuration and stage a **Chat only** replacement, acknowledging the restart and new-chat boundary. Restart, start a new chat and inspect its effective tools and retained old conversation.

### Expected results

1. The owner can reach task access without repeating onboarding; the existing profile is chat-only and cancel changes neither the saved profile nor transcript.
2. Reviewed-file access cannot be saved without its explicit confirmation; changing the selection clears the confirmation. Unsupported fields or modes and unauthorized sessions cannot grant tools or alter the manifest.
3. The new generated profile is bound to the approved endpoint and dedicated directory, lists only `read_file`, `write_file`, `edit_file` and `edit_files` with ask decisions, and enables supported steering. Its current limits are one hour per turn, 64 model turns, 96 tool calls, 400,000 reported session tokens, 32,768 context bytes, a 16,384-byte automatic checkpoint threshold and 4,096 summary output tokens; missing usage can stop further admission. Saving contacts no model. The original chat remains bound to its prior profile and history; the staged change needs restart and an explicit new chat.
4. Plan permits the individually approved read but does not perform a write. The denial and cancelled pending request cause no write. Each supported approved operation presents its complete bounded target and arguments or exact edit preview and needs its own decision.
5. Readback and attempt records agree: only each explicitly approved operation affects its intended file; denial, cancellation, replay and the untouched control cause no change. Batch edits replace files individually with local recovery; they are not assumed atomic. The profile does not grant shell commands, plugins, MCP or linked profiles, and ordinary generated file review does not enable general approval for unrelated clients or operations.
6. The replacement starts a new chat with no file tools; no extra file authority carries over. The previous conversation and profile history remain available under their original binding, and no old decision authorizes a new operation.

### Negative / recovery cases

- Refuse an incomplete, oversized or wrong-target preview and a changed or stale selection; retry only after a fresh exact review. Do not expand the workspace or grant extra tools to make a case pass.
- Generated native profiles target Linux and macOS. Record an unsupported platform or absent compatible Harness build as blocked; do not infer parity from another OS or an existing host-managed profile.

### Pass criteria

- Normal owner settings stage, apply and downgrade the reviewed profile with each exact operation independently decided and durable file effects verified.

### Fail criteria

- Unconfirmed or unauthorized access grants file tools, an incomplete preview is approved, a denied or cancelled operation changes files, a decision is reusable, or downgrade silently moves history or retains tools in the new chat.

### Blocked criteria

- The selected OS, owner session, compatible exact builds, approved real local model, controlled test directory or reviewer is unavailable.

### Evidence

- Build and OS identities, sanitized UI states and decisions, profile tool and limit summary, exact operation counts, before/after digests and conversation identifiers. Never retain keys, real file contents or private paths.

### Cleanup

- Stop only fixture processes, remove disposable profiles and files, and revoke synthetic credentials after retaining sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
