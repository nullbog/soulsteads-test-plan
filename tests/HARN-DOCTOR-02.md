---
type: "Soulsteads Test Case"
title: "HARN-DOCTOR-02: Probe the exact approved local model and distinguish feature results"
description: "Executable Soulsteads test case HARN-DOCTOR-02."
tags: ["soulsteads", "test-case", "38-harness-route-and-recoverable-controls", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-DOCTOR-02"
x-soulsteads-source: "journeys/38-harness-route-and-recoverable-controls.md"
x-soulsteads-phase: "38-harness-route-and-recoverable-controls"
x-soulsteads-order: 302
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Harness operator and independent evidence reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model-route", "disposable-doctor-profile", "independent-probe-and-effect-counters"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "model-runtime"], "variant_model": {"qwen38": "qwen38", "qwen4": "qwen4", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen38", "qwen4", "halogen-qwen3-8-flash-next"]
---

# HARN-DOCTOR-02: Probe the exact approved local model and distinguish feature results

Source: [journeys/38-harness-route-and-recoverable-controls.md](../journeys/38-harness-route-and-recoverable-controls.md)

**User job:** Check whether the exact provider and model can serve basic inference, SSE, a function selection and a synthetic image.

**Products:** Harness

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P1

**Variants:** qwen38, qwen4, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- An exactly mapped and explicitly approved local model and endpoint, disposable profile, request counters and an effect sentinel. Use only the generated diagnostic prompt and PNG.

### Steps

1. Run `doctor --live --json` using the selected approved profile and a missing disposable home. Capture the matching synthetic text result and request count.
2. Run `doctor --live streaming,tools,vision --json` and retain each probe result and exit status. Count requests independently and check that no custom wire-body property reaches the endpoint.
3. Compare results with the retained observation for this exact route. Repeat a failing feature alone if the route returns a different result and keep both outcomes.
4. For one probe compare a deliberately mismatched response, HTTP failure or adapter limitation using a separate counted synthetic peer. Compare stderr and JSON to the planted response marker.

### Expected results

1. At most one bounded text request reaches the selected provider. The report identifies the observation without printing provider response text. The home stays absent.
2. There is at most one request per requested feature. Streaming requires decoded SSE and the tools check recognizes the synthetic function without executing it.
3. The retained run matched streaming and tool selection on all three routes. qwen4 matched the image. The qwen38 and Halogen runs recorded an HTTP 400 provider error for vision. A new observation is recorded for its own build and route.
4. The report labels the fixture failure by category, omits raw response content and makes no automatic retry.

### Negative / recovery cases

- Record unsupported, provider error and unexpected reply separately. An unavailable route blocks that variant. Never use another model as its evidence.

### Pass criteria

- The exact selected model returns independently observed evidence for each requested feature, with any recorded failure attributed to its own probe.

### Fail criteria

- A report treats a provider failure as a matching observation, claims SSE without decoded stream evidence, executes a function or sends non-diagnostic input.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Exact model and Harness revision, private approval reference, redacted feature results, provider request counts, exit statuses and zero effect/home creation.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
