---
type: "Soulsteads Test Case"
title: "SUITE-BG-01: Operate detached suite work through review, correction, questions and recovery"
description: "Executable Soulsteads test case SUITE-BG-01."
tags: ["soulsteads", "test-case", "37-scoped-chat-and-harness-work", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-BG-01"
x-soulsteads-source: "journeys/37-scoped-chat-and-harness-work.md"
x-soulsteads-phase: "37-scoped-chat-and-harness-work"
x-soulsteads-order: 300
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Soulsteads Suite", "Harness", "Model Router"]
x-soulsteads-role: "Isolated engine operator and independent reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "approved-local-chat-route", "private-background-workspace", "held-review-correction-and-question", "stopped-restore-target", "independent-request-and-effect-counters"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["suite", "harness", "model-router", "model-runtime"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# SUITE-BG-01: Operate detached suite work through review, correction, questions and recovery

Source: [journeys/37-scoped-chat-and-harness-work.md](../journeys/37-scoped-chat-and-harness-work.md)

**User job:** Leave a bounded suite task running and later perform each separately scoped operator decision.

**Products:** Soulsteads Suite, Harness, Model Router

**Role:** Isolated engine operator and independent reviewer.

**Human gate:** true (approve the exact local route and review each fixture effect).

**Automation class:** cli

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Use a pinned suite image and immutable component/source record on one engine, an approved instrumented local `local-chat` route, an existing private data volume, an explicit scratch workspace and a separate stopped restore target. Hold a model response and file review on demand.
- Record the original default-profile digest and known old receipt. Prepare a bounded continuation and question-enabled task with independent markers and exact expected synthetic files. Do not submit tasks to a shared or production volume.

### Steps

1. From a piped new exec process run `soulsteads-suite background start --label LABEL -` and record the returned task ID and launch certainty. Close that exec and inspect the same running task from a fresh one.
2. With the task active, issue `background steer TASK_ID CORRECTION` once. Inspect the acknowledgement and the later recorded correction state or provider request. Retry the command only under a new explicit fixture authorization.
3. Inspect one held file operation using `background status TASK_ID --review` and deny it with its exact request ID. Review and approve a separate eligible write. For each task collect `background wait TASK_ID --follow --seconds 90 --result`. Independently compare the journal and actual file bytes, including the final newline, before scoring the model’s reply.
4. On the same volume start another task with `background start --questions`. Observe `needs_input` in redacted status and inspect through `background question TASK_ID`. Try a wrong task ID, stale answer and file approval against the question. Submit exactly one eligible `background answer TASK_ID REQUEST_ID 2` and check the real next reply.
5. Start and then stop or cancel a separate held task. Verify ordinary wait expiry leaves a task active, cancellation settles the exact task, and a process/container stop leaves accurate stopped/interrupted evidence. Inspect using `work` and the journal before taking any further action.
6. Restore a stopped backup on an independent disposable target with the same pinned image, then inspect the original receipt and question profile. Compare both volumes, profiles, recorded writes and Router/model counters without launching replacement work.

### Expected results

1. Launch acknowledges the exact worker lease or reports unconfirmed. Closing only the launcher does not stop its worker. Reopening reads the original task without another model dispatch.
2. A queued correction is not called applied until the matching journal or peer observation confirms delivery. A mismatched or stopped task cannot accept it, and no additional prompt turn is created.
3. The denied write has one denial, no successful write and unchanged or absent output. The approved operation has one successful write with exactly the reviewed bytes. A completed turn with zero tool calls fails the write check. Record missing or incorrect reply text separately, even when the file checks pass.
4. The separate question profile keeps the original defaults and receipts. Ordinary status omits question details. Only the exact outstanding numbered answer reaches the model. A question cannot be answered by approval or authorize a file operation.
5. Timeout of a local wait is distinct from cancellation. Stop, cancellation and interruption have exact task-scoped evidence and do not imply undo. `work` and recovery expose inspection rather than automatic replay.
6. Offline inspection on the restore target presents the same durable records and exact workspace bytes with controlled private ownership. The original volume is unchanged and neither instance duplicates work.

### Negative / recovery cases

- Compare stale receipt, unavailable Router, missing credential, unrelated task, worker death and cross-profile continuation. A failed model discovery at startup leaves the live workflow unqualified.
- Use a fixture reply that claims success without calling the tool, then a second fixture that performs the approved write but misreports the byte count. The first fails the effect check. The second preserves the verified write and fails the reply check. Retain the original result if a fresh task or revised prompt later succeeds.

### Pass criteria

- The selected engine completes the same running task across new exec processes, verifies one correction and each separately scoped decision, and preserves recoverable state and prior effects after stop/restore.

### Fail criteria

- Work is silently relaunched, a correction or question is applied to the wrong task, a decision is reused, a refusal writes a file, an approved write is missing or incorrect, old state is replaced, or restore replays work.
- A test accepts a reply as proof of a file change, skips the file check after an unexpected reply, or hides an unsuccessful first attempt.

### Blocked criteria

- The selected engine, exact image, approved model route, existing private data volume, held requests or independent restore fixture is unavailable.

### Evidence

- Image and component revisions, engine, approved route and served model, context size, masked task/run/attempt IDs, dispatch and tool counters, exact file/profile/state digests, original and restored volumes, stop and recovery observations.
- Keep the first attempt and each repeat separate. Record changes to the prompt, the terminal status, independent byte comparison and reply check for each attempt. Omit private task text and answers.

### Cleanup

- Settle held tasks, stop the disposable suite and Router, and remove only temporary containers and original/restore test volumes after recording private evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## Pass criteria

- Each selected variant has an independent run record with matched fixture, action and outcome evidence.
- Inspection, questions, choices and file approvals remain scoped to their documented session, task and attempt.

## Fail criteria

- An unrelated scope is used, a disallowed action occurs, a replay duplicates an effect, or an unrun observation is reported as qualified.
