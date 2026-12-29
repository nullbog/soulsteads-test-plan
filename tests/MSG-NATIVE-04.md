---
type: "Soulsteads Test Case"
title: "MSG-NATIVE-04: Verify a chat approval against a real local model"
description: "Executable Soulsteads test case MSG-NATIVE-04."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-NATIVE-04"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 250
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness", "Chat Connector", "ACP"]
x-soulsteads-role: "Local fixture operator and independent reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "private-telegram-fixture", "disposable-workspace", "tool-attempt-counter"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["messaging", "harness", "model-runtime", "chat-connector"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# MSG-NATIVE-04: Verify a chat approval against a real local model

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Confirm an approval actually gates a local Harness write from a chat conversation.

**Products:** Agent Messaging, Harness, Chat Connector, ACP

**Role:** Local fixture operator and independent reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use the Messaging checkout and a trusted native Harness binary. Set `SOULSTEADS_TEST_HARNESS` to its absolute path. Set `SOULSTEADS_TEST_ENDPOINT` to the authorized literal loopback or Tailnet Chat Completions base ending in `/v1` and `SOULSTEADS_TEST_MODEL` to the exact served model name.
- The Telegram Bot API is simulated locally. The live command makes actual model requests. Do not supply a bot token, a live account or a production working directory.

### Steps

1. Run `cargo test --locked --test telegram_approval_menu harness_approvals::native_file_review -- --ignored --exact --nocapture` using the in-process inference fixture.
2. Run `cargo test --locked --test telegram_approval_menu harness_approvals::native_file_review_live -- --ignored --exact --nocapture` for the selected real model.
3. Inspect the denial phase and compare requester, tool request, rejected participant, repeated click, subsequent provider request and workspace contents.
4. Inspect the approval phase and compare the approved preview, exact output bytes and total provider calls. Verify the temporary working directories are gone afterward.

### Expected results

1. Exactly one test runs with a local Harness process. The disabled case records a cancelled attempt with one inference. Explicit denial and approval record one tool outcome each and a second inference. No external model request is needed for this control.
2. Exactly one live test runs. Both phases reach the selected model through the local relay. A matching write preview is received from the simulated poller before any file exists.
3. An unrelated account has no effect. The requester denies once. A conflicting replay cannot create the file. One initial inference and one tool-result inference are observed.
4. One approved file named `proof.txt` contains precisely `TURN_APPROVED` without a trailing newline. No other workspace entry is created. The two provider requests and one preview agree with the single action. Cleanup leaves no fixture process or workspace.

### Negative / recovery cases

- Confirm a missing model ID, invalid server address or missing Harness executable cannot produce a green live result. Correct the environment and rerun under a fresh record.

### Pass criteria

- Both named tests run and the selected real model completes the allow and deny paths with exact local file evidence.

### Fail criteria

- Zero tests run, an unapproved file appears, a replay invokes the tool, the provider never sees the tool outcome, or the simulation is reported as an external Telegram account test.

### Blocked criteria

- No suitable Harness executable or authorized local tool-capable model is available.

### Evidence

- Build revisions, isolated endpoint class, model ID, sanitized test outcomes, test counts, tool-result request counts and exact byte comparison.

### Cleanup

- Confirm the local poller, fixture server and subprocesses are stopped. Remove test environment overrides. Leave the shared model server running.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
