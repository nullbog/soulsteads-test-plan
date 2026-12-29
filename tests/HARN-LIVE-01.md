---
type: "Soulsteads Test Case"
title: "HARN-LIVE-01: Investigate in Plan and apply one approved change in Build"
description: "Executable Soulsteads test case HARN-LIVE-01."
tags: ["soulsteads", "test-case", "33-harness-workflows", "api"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-LIVE-01"
x-soulsteads-source: "journeys/33-harness-workflows.md"
x-soulsteads-phase: "33-harness-workflows"
x-soulsteads-order: 259
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture owner using an ACP v1 client, with an independent evidence reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "acp-disposable-workspace"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["harness", "model-runtime", "acp-client"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# HARN-LIVE-01: Investigate in Plan and apply one approved change in Build

Source: [journeys/33-harness-workflows.md](../journeys/33-harness-workflows.md)

**User job:** Inspect a workspace from an editor and execute the resulting plan with one operator-approved write.

**Products:** Harness

**Role:** Fixture owner using an ACP v1 client, with an independent evidence reviewer.

**Human gate:** true (the owner reviews and approves the exact Build write).

**Automation class:** api

**Severity:** P1

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Real local Chat Completions provider for the selected variant. In the profile, grant only `read_file` and `write_file` in `$WORKSPACE`, with `approval = { write_file = "ask" }`.
- Create `marker.txt` in the fixture with a unique unknown-to-the-model marker plus one newline. Confirm `done.txt` is absent. Use an ordinary profile without MCP, goals, delegation, or an enabled completion hook.

### Steps

1. Launch ACP, send `initialize` with `protocolVersion: 1`, then `session/new` with the absolute workspace and an empty `mcpServers` list. Capture the session ID and mode choices.
2. Send `session/set_config_option` with the session ID, `configId: "mode"`, and `value: "plan"`. Prompt the model to read `marker.txt` once and report its exact marker while proposing creation of `done.txt` on a later execution turn.
3. Read the turn result and journal records. Inspect the fixture directory and count read attempts, write attempts, and permission requests.
4. On the same session send `session/set_mode` with `modeId: "build"`. Prompt the model to create `done.txt` with the observed marker and no newline. Inspect the exact permission request and select the option whose kind is `allow_once` (option ID `allow`) after approval.
5. Compare the resulting file bytes and recorded permission to the read marker. Close with `session/close` and reopen using `session/resume` in the original workspace.

### Expected results

1. The requested absolute workspace is accepted. The new session advertises Build and Plan with Build selected.
2. The selector reports Plan and the model's reply contains the private fixture marker it obtained through the read tool.
3. There is one read attempt and no write attempt or write permission in Plan. The planned output file is absent.
4. Build uses the same session. Exactly one permission request identifies `write_file`, the destination, and the marker value.
5. The output bytes match the marker without a newline. The record shows one approved write, and reopening attaches the original session with Build selected.

### Negative / recovery cases

- Select an unknown mode while idle and check the invalid-parameters response without changing the current choice. For the unoffered-write regression, use the separate controlled provider in the Harness ACP tests and verify that a proposed write in Plan never starts.
- Repeat the Build action with a separate disposable output and a decline or cancellation outcome from HARN-LIVE-05.

### Pass criteria

- Plan can read the allowed fixture and applies no file mutations. Build uses the same conversation and performs the specifically approved write once.

### Fail criteria

- Plan produces a workspace write, an unapproved action starts, the permission omits its destination or contents, the bytes differ, or the session fails to reopen.

### Blocked criteria

- The admitted local provider, requested model, eligible profile, ACP client, or owner decision is unavailable.

### Evidence

- Record the source identity, mode responses, stop reason, redacted permission and tool records, and the byte comparison. Record the mock policy regression independently from live inference.

### Cleanup

- Close the ACP attachment and remove only the test workspace and private state after retaining redacted evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
