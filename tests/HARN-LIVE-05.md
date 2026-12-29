---
type: "Soulsteads Test Case"
title: "HARN-LIVE-05: Verify official ACP approval, decline and cancel outcomes"
description: "Executable Soulsteads test case HARN-LIVE-05."
tags: ["soulsteads", "test-case", "33-harness-workflows", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-LIVE-05"
x-soulsteads-source: "journeys/33-harness-workflows.md"
x-soulsteads-phase: "33-harness-workflows"
x-soulsteads-order: 267
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture owner authorizing the declared decisions, with an independent evidence reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "official-permission-fixture"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["harness", "model-runtime", "acp-client"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# HARN-LIVE-05: Verify official ACP approval, decline and cancel outcomes

Source: [journeys/33-harness-workflows.md](../journeys/33-harness-workflows.md)

**User job:** Control a model's proposed file changes and observe exactly which decision produced an effect.

**Products:** Harness

**Role:** Fixture owner authorizing the declared decisions, with an independent evidence reviewer.

**Human gate:** true (approve the fixture's named allow, reject, and cancel scenarios before running the official client).

**Automation class:** cli

**Severity:** P1

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use the exact Harness checkout and built executable. The selected provider is a real local tool-capable model. Build dependencies for the official Rust ACP client test must be present.
- Use a fresh workspace with an empty `notes` directory, a new state directory, and a profile granting only `write_file` with `approval = { write_file = "ask" }`. Set `limits.max_tool_calls = 1` and instructions to make the requested write once and report refusal without retrying.

### Steps

1. Verify the candidate binary identity and the fixture's allowed destination. Confirm all three output filenames are absent. Review the fixture's canned allow, reject, and explicit session cancellation with the owner before authorizing the test.
2. From the Harness source checkout run `LIVE_BIN="$HARNESS" LIVE_CFG="$PROFILE" LIVE_HOME="$STATE" LIVE_WS="$WORKSPACE" LIVE_OUT="$PRIVATE_TRANSCRIPT" cargo test --locked --test acp live_official_rust_client_allow_reject_and_cancel -- --ignored --exact`.
3. Inspect the three entries in the private transcript. Compare permission counts and the stop reason for each scenario.
4. Read back `notes/rs-allowed.txt` and check that `notes/rs-rejected.txt` and `notes/rs-cancelled.txt` are absent.

### Expected results

1. The admitted fixture contains only the stated write grant, no prior matching output, and a recorded owner decision for the three declared effects.
2. The ignored-by-default official Rust client test executes once against the actual selected model and reports a passing result.
3. Each scenario has exactly one permission request. Allow and reject return EndTurn after their respective decision, and explicit session cancellation returns Cancelled.
4. The approved file contains exactly `RS_ACP_OK 3306` without a trailing newline. The denied and cancelled scenarios produced no file.

### Negative / recovery cases

- If cancellation returns without its expected stop reason or a rejected/cancelled path exists, preserve that state and mark the variant failed. A repeat uses a fresh workspace and private state.

### Pass criteria

- The official client and real model demonstrate the three distinct permission outcomes, with the single allowed file verified byte for byte.

### Fail criteria

- A permission is missing or duplicated, the cancelled run does not settle, or either disallowed scenario writes a file.

### Blocked criteria

- The approved fixture, build, official client test, or a real tool-capable endpoint for the named model is unavailable.

### Evidence

- Record version and digest, redacted transcript entries, exact permission counts, stop reasons and byte or absence checks.

### Cleanup

- Close the official-client test processes, retain sanitized evidence, then remove only their disposable state and workspace.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
