---
type: "Soulsteads Test Case"
title: "HARN-LIVE-02: Select declared reasoning effort from an editor"
description: "Executable Soulsteads test case HARN-LIVE-02."
tags: ["soulsteads", "test-case", "33-harness-workflows", "api"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-LIVE-02"
x-soulsteads-source: "journeys/33-harness-workflows.md"
x-soulsteads-phase: "33-harness-workflows"
x-soulsteads-order: 266
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture operator and independent evidence reviewer."
x-soulsteads-severity: "P2"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "reasoning-relay", "typed-reasoning-policy"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "model-runtime", "acp-client"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# HARN-LIVE-02: Select declared reasoning effort from an editor

Source: [journeys/33-harness-workflows.md](../journeys/33-harness-workflows.md)

**User job:** Select a model-supported setting and confirm the next request uses it.

**Products:** Harness

**Role:** Fixture operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** api

**Severity:** P2

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Configure `[provider.reasoning]` with the exact selected model, `supported_levels = ["low", "high"]`, `mode = "fixed"`, and `baseline = "low"`. Set `provider.max_tokens = 1024` and allow only the read-only fixture tool `read_file`.
- Use an authorized loopback recording relay that forwards only to the selected local provider. Record the model, `reasoning_effort`, and `max_completion_tokens` at the real request boundary. Discard prompt bodies and credentials from relay logs.

### Steps

1. Launch ACP and create an attachment. Find the `effort` option in the returned `configOptions`.
2. Send `session/set_config_option` with `configId: "effort"` and `value: "high"`. Prompt the model to reply with `READY` using no tools.
3. Set `effort` to `"default"` in the same attachment and repeat the brief prompt.
4. Attempt to set `"medium"`, a level absent from this profile declaration. Compare request counts and the current selection.
5. Inspect the relay evidence and the terminal outcome for each turn.

### Expected results

1. The selected model exposes a `thought_level` configuration option with Profile default, Low, and High.
2. The selector reports High and a real model turn reaches `end_turn`.
3. The selector reports Profile default and the subsequent turn reaches `end_turn`.
4. ACP refuses the undeclared level with invalid parameters. Request counts stay at two and Profile default remains selected.
5. The selected provider received one `high` request and then one `low` request with the configured output cap. No tool attempts occur.

### Negative / recovery cases

- With a configured alternate model that has no reasoning policy, use the separate compatibility fixture to verify that the prior override is cleared rather than sent to that model. Test the fixed and adaptive default path separately when the latter is configured.

### Pass criteria

- Both declared-setting requests are observed in order at the real provider boundary and both return a completed turn.

### Fail criteria

- An undeclared setting reaches the provider, the selected model or cap differs, or either qualifying turn stops with an error.

### Blocked criteria

- The exact model or an authorized relay is unavailable, or the provider cannot accept the declared request format. Record the provider response and keep the setting unsupported for that lane.

### Evidence

- Record model, cap, effort field, response status, and ACP option results. The test measures request handling, not the provider's internal reasoning behavior.

### Cleanup

- Close ACP and the dedicated relay. Preserve sanitized request facts and remove only fixture state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
