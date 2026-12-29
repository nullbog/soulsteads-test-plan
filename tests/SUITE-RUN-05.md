---
type: "Soulsteads Test Case"
title: "SUITE-RUN-05: Route real local inference through Messaging and ACP"
description: "Executable Soulsteads test case SUITE-RUN-05."
tags: ["soulsteads", "test-case", "31-container-installation", "journey"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-RUN-05"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 261
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Soulsteads", "Model Router", "Agent Messaging", "Harness", "ACP"]
x-soulsteads-role: "Local operator and independent reviewer with permission to stop a disposable suite."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "approved-local-model", "isolated-marker-files", "private-owner-browser", "acp-client"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["suite", "model-runtime", "messaging", "harness", "router", "acp"], "lane_build": true, "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# SUITE-RUN-05: Route real local inference through Messaging and ACP

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Connect a local model to the suite once and verify both browser and editor tools against actual workspace data.

**Products:** Soulsteads, Model Router, Agent Messaging, Harness, ACP

**Role:** Local operator and independent reviewer with permission to stop a disposable suite.

**Human gate:** false

**Automation class:** journey

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use the exact approved local model with Chat Completions, streaming, tool support and a tested context limit. Record the exact model and server build. The Halogen variant maps to `halogen-qwen3.8-flash-next`.
- Use independent fresh projects for initial model variables and browser setup. Only one may use a given port set. Reserve separate marker files for Messaging and ACP.

### Steps

1. Before first enrollment on project A, export `SOULSTEADS_MODEL_URL`, `SOULSTEADS_MODEL` and `SOULSTEADS_CONTEXT`. Start the suite. Check saved alias and route status privately.
2. On project B leave the model unset. Enroll in Router using the dashboard and choose **Check live models**. Review alias, enable tools and streaming, save and restart.
3. On each installation create a unique random line in `/data/workspace/proof.txt` without including it in the prompt. In Messaging ask the local agent to read and repeat that file.
4. Run `soulsteads-acp connect --config /data/acp/client.json` in the container. Send `initialize`, `session/new` for `/data/workspace` and `session/prompt` for a different independent file.
5. Recreate with the same state. Sign in again, compare the transcript and check that inference did not repeat.

### Expected results

1. Router verifies the selected server and advertises `local-chat` with the chosen model and capabilities. The client key is separate from browser enrollment.
2. The fresh local route suggests `local-chat`. An explicit alias edit survives until changed by the operator. Both projects can serve the reviewed `local-chat` alias after activation.
3. A completed native turn contains the exact unique marker from that installation. The browser, saved transcript and tool observation agree.
4. The authenticated WebSocket bridges to Harness and emits tool activity, an assistant chunk with the second marker and `end_turn`. The separate browser conversation contains no ACP turn.
5. The existing owner and completed marker turn persist. No original prompt is dispatched on restart or login.

### Negative / recovery cases

- Try a disposable fresh setup with only one model variable. Startup must fail clearly before creating a route. Restore the pair. A missing alias cannot be reported as a successful model connection.

### Pass criteria

- Both setup routes and both clients prove an independent real file read through the selected local model. Replacement retains native state.

### Fail criteria

- The model never receives the request, the marker is absent, credentials cross product boundaries, or one client receives another client’s session.

### Blocked criteria

- The named model or required capabilities, browser or ACP client is unavailable. Do not substitute a recorded fixture response.

### Evidence

- Masked model and route status, client and image digests, distinct file marker digests, terminal chat state, ACP event sequence and retained transcript.

### Cleanup

- Close both isolated projects, remove their files and disposable volumes and leave the external model server running.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
