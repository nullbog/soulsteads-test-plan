---
type: "Soulsteads Test Case"
title: "MSG-NATIVE-01: Verify native first reply, correction and recall after replacement"
description: "Executable Soulsteads test case MSG-NATIVE-01."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-NATIVE-01"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 242
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Harness"]
x-soulsteads-role: "Enrolled owner and independent reviewer of disposable native sessions."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["approved-local-model", "private-owner-browser", "correction-provider", "packaged-messaging"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["messaging", "harness", "model-runtime"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}, "lane_build": true}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# MSG-NATIVE-01: Verify native first reply, correction and recall after replacement

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Choose Soulsteads in a browser, repair an invalid profile and resume the selected conversation after a restart.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner and independent reviewer of disposable native sessions.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Build `harnesses-current`, install Chromium and Playwright and select one approved local model. Use a dedicated literal loopback HTTP endpoint or a local relay restricted to the single approved model and Chat Completions.
- Have a separate fixture for rejecting an invalid model ID. Record the container and Harness source revisions. Start from a new random project and volume.

### Steps

1. Use the private-terminal workspace quickstart with `HARNESS_BASE_URL` set. Enroll the owner and select **Continue setup → Soulsteads Agent Harness**.
2. With the rejecting fixture, submit a turn using a deliberately incorrect model, then open **Configuration → Model and endpoint → Correct model or API key**.
3. Stage a corrected profile, cancel it, then stage it again, restart and explicitly choose **Start new model chat**.
4. Against the actual authorized model, run `node tests/fixtures/browser-container-native-harness.mjs docker "$IMAGE" --live` with the two exported model variables documented in Messaging’s container guide.
5. Inspect the live run’s mode actions and replacement. Check the second request and the provider’s final response.
6. Sign out and verify the current Workspace access response. Compare the provider counters before and after sign-out.

### Expected results

1. The read-only approved endpoint is visible. Protocol, exact model ID and explicit key choice are available without starting a model request.
2. The turn records a failure. The owner sees correction guidance and never sees a previously supplied credential.
3. Cancel restores the previous configuration. A pending change blocks dispatch. After restart the old transcript remains attached to the old profile and the new chat starts empty.
4. A fresh browser installation accepts the model, receives a completed random-label reply, exposes the connected model and confirms reply status for this run.
5. Plan and Build require review, show the selected value and trigger no inference. The replacement container keeps the same conversation. The model recalls the first label when the second prompt omits it.
6. Anonymous access returns 401 and the provider saw exactly two ordinary chat requests. No generated profile gained tools.

### Negative / recovery cases

- Repeat the local setup without an approved endpoint. The unavailable native option explains the host setting. A previous saved destination cannot be silently changed by the browser.
- Replay a consumed mode change and try a mode change on a non-native backend. Neither attempt dispatches a model request or changes permission settings.

### Pass criteria

- All stages preserve native profile identity and history. The selected real model completes both live turns and recalls the unique label after replacement.

### Fail criteria

- A saved model alone reports readiness, history is silently rebound, the second turn loses context, a profile grants tools unexpectedly or a stale change is accepted.

### Blocked criteria

- The exact model, browser, native image, correction fixture or approved endpoint is unavailable. A synthetic reply cannot substitute for the local model.

### Evidence

- Image and executable revisions, model ID, masked profile status, chat ID digest, terminal states, readback marker digest and exact request counters.

### Cleanup

- Stop both providers and the test project. Remove only the random fixture volume and disposable credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
