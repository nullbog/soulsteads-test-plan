---
type: "Soulsteads Test Case"
title: "SUITE-RUN-08: Run and recover an isolated background task through the bundled Router"
description: "Executable Soulsteads test case SUITE-RUN-08."
tags: ["soulsteads", "test-case", "31-container-installation", "journey"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-RUN-08"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 264
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Soulsteads", "Harness", "Model Router", "Agent Messaging", "ACP"]
x-soulsteads-role: "Disposable suite operator and independent file/evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "approved-local-chat-route", "private-background-workspace", "held-handoff-control", "independent-request-and-effect-counters", "stopped-restore-target", "question-profile-upgrade"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["suite", "harness", "model-router", "model-runtime"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# SUITE-RUN-08: Run and recover an isolated background task through the bundled Router

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Start a reviewed task through the running suite, close the launcher, and recover the original task and verified files without exposing the Router credential.

**Products:** Soulsteads, Harness, Model Router, Agent Messaging, ACP

**Role:** Disposable suite operator and independent file/evidence reviewer.

**Human gate:** true (review the real local route, isolated test data, exact file operations and recovery target).

**Automation class:** journey

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Build the exact combined image for the selected engine. Use a disposable named volume, an authorized real local `local-chat` route with tool calls, streaming and usage reporting, and a scoped saved Router client key. Record the image digest, bundled Harness and Router revisions, model/runtime identity and applicable limits.
- Use independent request and file-effect counters, a held loopback protocol control, and a stopped backup target. Keep ACP and default Messaging as separate controls. Use only synthetic markers. Follow the [suite background instructions](https://github.com/soulsteads/soulsteads/blob/feat/integrated-runtime-20261229/docs/CONTAINER.md#run-a-native-background-task).

### Steps

1. Check the active Router and run `soulsteads-suite background list` through `docker exec` or `podman exec`. Locate `/data/background/workspace` and confirm the exact four file grants all require review. Attempt `background worker`, `background start --config …` and `background start --home …` against disposable paths.
2. Seed a unique marker under the background workspace. Start the real-model task with `engine exec -i CONTAINER soulsteads-suite background start --label 'Review fixture' -`, using the selected engine in place of `engine`. Record the task ID and close the launcher. Observe `list`, `status` and `wait --follow` through fresh exec processes. Use the held control to exercise viewer expiry separately.
3. Inspect each exact `status --review` proposal before deciding. Deny one proposed write and approve a fresh, expected write. Read the actual result and reconcile it with the owning session and a separate file counter. Confirm similar files in the ACP and Messaging workspaces were untouched.
4. On that already initialized volume, start a fresh task with `background start --questions`. Ask for one synthetic clarification with an expected numbered reply. From fresh exec processes, inspect `needs_input`, read the private `background question TASK_ID`, try an unrelated or wrong-type approval, and submit one displayed choice with `background answer TASK_ID REQUEST CHOICE`. Retrieve the actual reply and compare the original profile bytes, existing receipt, question profile grants and owning journal.
5. In scratch branches, revoke or invalidate the saved Router key and alter the fixed background profile. Try a new `start` in each branch while checking model request counts. While the key is unavailable, inspect or cancel the existing held task. Restore the original profile and use a reviewed valid credential only after observing the refusal.
6. Stop the suite with a held task, preserving its receipt and private journal. Restore the stopped backup to a separate disposable volume and start the same suite revision with its saved ports. Inspect the completed task and its output, then reconcile the interrupted task with the actual files before any deliberate continuation.

### Expected results

1. The ready suite resolves the fixed background state and workspace. Only public controls are available. Hidden worker and override attempts create no additional task and send no model request.
2. The real local route serves the task after the launcher exits. A short viewer timeout leaves the task active. If the launcher reports `unconfirmed`, the original ID is used to check eventual readiness without starting a second task.
3. The denied proposal does not write. The approved proposal produces one verified result with the expected bytes and an owning run record. The background, Messaging and ACP homes and workspaces stay separate.
4. Only the explicit opt-in offers `ask_operator`. The separate questions profile keeps the same file grants and approvals. Original profile bytes and existing receipts remain intact. Ordinary status omits question text; question and answer controls receive no Router key. Wrong task, request and operation types cannot decide the question. The exact selected number is recorded once and the real reply reflects that choice.
5. A rejected Router credential or changed pinned profile prevents a new model dispatch. The scoped key is never an argument, terminal value or evidence attachment. Local inspection and cancellation remain available when only the Router credential is unavailable.
6. The completed receipt, journal and verified artifact survive restoration. The active task may report interrupted and requires effect reconciliation. Restoring or starting the suite does not replay it or refresh its limits.

### Negative / recovery cases

- Check the wrong task ID and wrong approval ID in the disposable suite. Try an out-of-range or repeated choice and cancel a separate pending question. Use the exact current ID for a later decision. Compare model requests and effect counts before and after recovery. Distinguish an offline expected refusal or held protocol fixture from a successful real local task.

### Pass criteria

- Real inference, single reviewed file effect, explicit question opt-in, separate selection and approval controls, protected Router authority and inspected restore are evidenced for the selected engine.

### Fail criteria

- A hidden or authority-overriding launch runs, a default task gains the question tool, a choice grants permission, a duplicate effect occurs, the credential is disclosed, or restore repeats work or loses the completed result.

### Blocked criteria

- The selected Linux engine, current combined image, real configured local model, scoped route, reviewer, private backup target or independent counters are unavailable.

### Evidence

- Exact engine, image/product builds, model identity, redacted task/run relationships, expected refusal categories, request/effect counts, actual output digest and comparisons after restore. Keep keys, review codes, private file contents and raw journals in the fixture.

### Cleanup

- Stop the fixture suite and held model control. Revoke any disposable credentials and remove only the dedicated volumes and backup after preserving sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
