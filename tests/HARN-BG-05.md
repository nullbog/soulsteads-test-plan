---
type: "Soulsteads Test Case"
title: "HARN-BG-05: Answer an opted-in operator question through standalone container exec"
description: "Executable Soulsteads test case HARN-BG-05."
tags: ["soulsteads", "test-case", "35-harness-background", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-BG-05"
x-soulsteads-source: "journeys/35-harness-background.md"
x-soulsteads-phase: "35-harness-background"
x-soulsteads-order: 288
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Disposable container operator and independent question/effect reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "approved-local-model", "default-and-opted-in-profiles", "held-question-control", "independent-request-and-effect-counters", "private-volume"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "harness-image", "model-runtime"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# HARN-BG-05: Answer an opted-in operator question through standalone container exec

Source: [journeys/35-harness-background.md](../journeys/35-harness-background.md)

**User job:** Use the installed CLI in a running Harness container to answer a specific clarification while preserving the original profile and separating choice from file authorization.

**Products:** Harness

**Role:** Disposable container operator and independent question/effect reviewer.

**Human gate:** true (approve the local model destination and synthetic choices, each separate file approval, and any recovery action).

**Automation class:** cli

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Build the exact standalone Harness image on the selected engine. Record the image and executable digests. Prepare a disposable private volume with the default profile, separate Harness home and workspace, and an authorized actual local tool-capable model. Keep a scripted held provider control separate from that model.
- Use the [container question walkthrough](https://github.com/soulsteads/soulsteads-agent-harness/blob/feat/integrated-runtime-20261229/docs/container-image.md#enable-operator-questions-for-a-task). Prepare an exact two-choice clarification, a distinct pending file action and independent request and file-effect counters. Give the file tool an explicit `ask` approval only in the disposable file-action control.

### Steps

1. Run `scripts/smoke-container.sh` for the selected engine. Verify help for the installed `question` and `answer` subcommands and their refusal on the terminal offline task. Launch a long-lived standalone container with the authorized loopback provider for the real-model lane.
2. Exercise the default profile from `docker exec` or `podman exec` and observe its real request schema. Save its profile and receipt digests. Prepare a separate `questions.toml` which explicitly adds only `ask_operator`. Launch a fresh task with the new profile and two exact numbered choices supplied as synthetic test context.
3. Wait for `needs_input`. Check that ordinary status, list and wait omit the question, then read the full question and its current request through `background question` in a private terminal. Try a stale request, another task ID, out-of-range choice and `background approve` for a question request.
4. Submit one displayed choice through `background answer TASK_ID REQUEST CHOICE`. Try a second choice for the same request and observe the actual model reply. In the held file-action control verify answering a question leaves the separate write awaiting its own approval. Check exact output against the fixture counter and journal.
5. Cancel a separate pending question, then stop and replace only the disposable container using the preserved volume. Inspect the terminal and completed receipts and verify the old question cannot be read or answered on the replacement. Compare the original profile, home and any reviewed artifact with the baseline.

### Expected results

1. The packaged commands advertise their native arguments and reject terminal-task controls. The offline refusal and process shutdown qualify the installed CLI boundary. A real model is required for the remaining inference steps.
2. The ordinary profile does not offer `ask_operator`. The new detached task offers it only under the explicit grant, while the default profile bytes and existing receipts survive.
3. Ordinary views show the task's wait state without private question text or choices. The private view shows the exact live question and numbered options. Wrong requests, wrong tasks, invalid numbers and approval commands cannot submit a selection.
4. The first valid number supplies one choice to that run. Repeated submission fails. The real model returns the expected result and the journal reconciles the question attempt. The separate file proposal can execute only under its own tool policy and exact decision.
5. Cancellation settles the question without delivering another answer. The replacement keeps the terminal receipts and original profile; opening or inspecting the volume does not replay the task or use an old choice.

### Negative / recovery cases

- Try a freeform answer, a mismatched question-enabled profile and continuation with changed tool grants. Compare the owning journal and independent effect counters. Use a fresh session to change grants. Keep native help, offline refusal and scripted results separate from actual model behavior.

### Pass criteria

- The exact installed image completes a real opted-in question round, rejects cross-control and stale submissions, preserves the original profile and reconciles cancellation and replacement without replay.

### Fail criteria

- The default profile can ask, question details leak into ordinary status, a selection grants authority, a later answer replaces the first, or container replacement replays effects.

### Blocked criteria

- The selected Linux engine, exact standalone image, real authorized local model, isolated volume, reviewer or required held control is unavailable.

### Evidence

- Engine and build IDs, exact model/adapter, redacted task and request relationships, choice and attempt counts, refusal categories, output comparison and replay counters. Keep private review contents, journals and credentials off shared records.

### Cleanup

- Cancel remaining fixture work, stop the disposable container and held peer, and remove only their temporary volume and local profiles after evidence is reviewed.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
