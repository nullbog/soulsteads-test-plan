---
type: "Test Journey"
title: "Harness background work and long-session continuity"
description: "Qualify detached native tasks, scoped decisions, recovery and bounded checkpoints on local and separately approved hosted models."
tags: ["soulsteads", "test-plan", "journeys", "harness", "background"]
timestamp: "2026-12-29T06:00:00Z"
x-soulsteads-path: "journeys/35-harness-background.md"
---

# Harness background work and long-session continuity

Each case has independent `local` and `provider` records. `local` uses an approved real local model; `provider` means a separately authorized hosted model and budget. Record the exact Harness executable digest, revision, adapter, model and runtime or provider identity for each. Before dispatch, inspect the effective destination and grants offline; use only synthetic data, a private Harness home and a disposable workspace. Hosted requests can incur charges and transmit prompts and approved tool results to the selected provider. An approved destination, test data and budget are prerequisites, not evidence of execution. Controlled protocol fixtures can establish error and timing behavior but never substitute for a real model result. Keep prompts, credentials, private paths and raw journals out of shared evidence.

ACP Plan/Build is covered by [HARN-LIVE-01](../tests/HARN-LIVE-01.md), reviewed edit undo/redo by [HARN-LIVE-03](../tests/HARN-LIVE-03.md), usage reconciliation by [HARN-LIVE-04](../tests/HARN-LIVE-04.md), and attached-session usage and manual compaction by [CHAT-MENU-04](../tests/CHAT-MENU-04.md). These new cases qualify native detached operation and long-running checkpoints separately; they do not turn a prior passing result into a pass on another build or model.

## HARN-BG-01: Detach, observe and retrieve a native task

**User job:** Start a bounded task, close the launcher and inspect the actual outcome later without exposing its prompt in ordinary status.

**Products:** Harness

**Role:** Fixture operator and independent evidence reviewer.

**Human gate:** true (review the exact provider destination, disposable data and budget before requests).

**Automation class:** cli

**Severity:** P1

**Variants:** local, provider

### Preconditions / fixtures

- Prepare an isolated native Harness profile and private home with a controlled model destination, a harmless synthetic input and a bounded read-only task. Record grants, model, deadline, read timeout, and request/token limits. Use the same configuration, account and home throughout.
- A controlled delay relay or local protocol fixture is available for an independent wait-expiry control; it must not send actual user data or turn an unresponsive provider into a passing model result.

### Steps

1. Preview the selected destination and capabilities offline, then submit the synthetic prompt over standard input with `background start` and a non-sensitive label. Record the accepted task ID.
2. Close the launcher and inspect `background list`, ordinary `status` and `wait --follow` from a new terminal using the same home. In the held control, let a short viewer wait expire before releasing the request.
3. Inspect the recorded session and run IDs, phases, model responses, usage reports and tool attempts. Compare ordinary status and list with private review/result views without publishing their contents.
4. Wait for terminal completion, retrieve `status --result` and read the owning session journal and actual fixture result. Compare the reported terminal status to the actual result and tool effects.
5. In a separate controlled oversized-reply run, compare bounded terminal-safe result and `result_truncated` with the complete private journal.
6. Reopen the home from a fresh process, inspect the same task and identify each model and evidence source; separate actual-model results from controlled fixture outcomes.

### Expected results

1. The preview shows the intended destination and effective grants without a provider request. `accepted` identifies a detached worker, not a completed task.
2. The worker continues after its launcher closes; list/status identify the task. A viewer timeout reports `wait_expired` without cancelling the still-active worker, and followed updates are separate observations.
3. Progress and accounting match the journal; ordinary list/status omit prompts, review details and replies, and missing usage is not treated as zero.
4. Terminal status and actual output or effects agree. A successful status lookup alone is not evidence of task completion or correctness.
5. Oversized result output is terminal-safe, bounded and marked truncated while the original remains in the private journal.
6. The same task remains inspectable after reconnecting; real and synthetic provider observations are distinctly identified.

### Negative / recovery cases

- Use a wrong home or task ID and confirm it cannot disclose another task. After an expired viewer wait, reconnect and finish the original run; do not start a duplicate.

### Pass criteria

- Detached lifecycle, privacy, wait expiry, terminal result and journal reconciliation are separately observed with the real model and bounded controls.

### Fail criteria

- A viewer exit cancels the worker, ordinary status leaks private content, a timed-out wait is represented as completion, or result and journal disagree.

### Blocked criteria

- Approved destination, private home, controlled delay, model, fixture or reviewer is unavailable. Hosted authorization is not presumed.

### Evidence

- Build and model identities, redacted task/run IDs, commands, state transitions, usage counts, result length and fixture digest; no prompts, keys, private paths or raw journals.

### Cleanup

- Stop only the test worker and relay, revoke disposable access as applicable and remove the isolated workspace and home after retaining sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-BG-02: Bind approval, correction and interruption to the active run

**User job:** Review a proposed write, steer only the intended live task, and reconcile cancellation or worker loss without replaying an uncertain effect.

**Products:** Harness

**Role:** Fixture operator and independent reviewer who decides each displayed write.

**Human gate:** true (review each exact operation and any hosted destination before action).

**Automation class:** cli

**Severity:** P0

**Variants:** local, provider

### Preconditions / fixtures

- Use a private native profile with only the required file grants and `write_file` set to ask, a disposable workspace and two isolated tasks. Use a controlled provider/relay for held permission, worker-loss and effect counters; qualify real-model behavior separately on the selected lane.
- Prepare a harmless synthetic output, independent pre/post hashes and a uniquely identifiable correction. The controlled stop targets only the test worker and records any in-flight effect.

### Steps

1. Start the first task and wait for a proposed write. Inspect `status --review` and record its task, run, attempt, operation and review request without exposing its contents.
2. Attempt a mismatched task or stale review request, then submit one decision for the exact current proposal and attempt to reuse or contradict it.
3. On a separate held proposal, queue a correction for the live task and query `steer-status`. Deny the original proposal if the correction changes it, then wait for the next eligible model boundary.
4. Inspect the correction's final status and model input or journal evidence; attempt to steer the finished task and query the old follow-up against a different run in the same session.
5. On an isolated held task, cancel and inspect the terminal state and actual file. On another, terminate only the worker during an identified operation and inspect the journal and actual effects before acknowledging any interrupted attempt.
6. Reconcile any unknown effect explicitly through the documented foreground recovery, then start a deliberate continuation in the same session and compare new task/run IDs, grants and file hashes.

### Expected results

1. Review displays the complete intended operation and its bound request; an undisplayable proposal is refused rather than silently approved.
2. Wrong or stale codes cannot authorize the write; one decision wins for the exact request and cannot be reused.
3. Steering returns a follow-up ID and initially reports its actual state. It does not alter an already pending tool approval; denial prevents that operation.
4. Injection is evidenced once at an eligible boundary, or an undelivered correction is reported honestly. Finished tasks and unrelated runs refuse stale steering or follow-up lookup.
5. Cancellation is cooperative and does not imply rollback. Worker loss is reported as interrupted or uncertain where applicable; actual effects and the journal are inspected without automatic replay.
6. Recovery explicitly addresses each unknown attempt before continuation; the new task and run are distinct, preserve session identity and grants, and do not repeat an already applied write.

### Negative / recovery cases

- A blank or oversized correction and a changed pending action are refused or require a fresh review. Verify no new write, then submit only a valid current decision.

### Pass criteria

- Exact decision binding, correction state, cancellation and interruption are evidenced independently; unknown effects are reconciled before deliberate continuation.

### Fail criteria

- Stale or cross-task approval executes, steering silently changes a pending action, or recovery automatically repeats an uncertain mutation.

### Blocked criteria

- A controllable held operation, exact reviewer decision, approved model destination or isolated worker is unavailable.

### Evidence

- Sanitized task/run/attempt relationships, decision and follow-up states, independent effect counts and before/after file digests. Keep review codes, prompt text and raw journal private.

### Cleanup

- Stop only test workers and relay and remove their isolated home and synthetic workspace after evidence is secured.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-BG-03: Bound summary budgets and provider limits

**User job:** Preserve a usable session when long-running work reaches checkpoint, provider, time or token limits.

**Products:** Harness

**Role:** Fixture operator and independent reviewer.

**Human gate:** true (approve the exact model destination, test data and cost ceiling).

**Automation class:** cli

**Severity:** P1

**Variants:** local, provider

### Preconditions / fixtures

- Use isolated long synthetic histories and an approved model with explicit context, auto-compaction, deadline, provider timeout and session token limits. Prepare an independent controlled provider for output-cap, missing-usage, failure and timeout lanes; never represent those synthetic responses as the real model.
- Record the summary budget default and a separate opt-in larger allowance, provider maximum, selected adapter and checkpoint identities. Do not share the test home with an older client when using version 3 reservations.

### Steps

1. Preview the profile and create a history eligible for manual and automatic compaction. Record its journal prefix and current checkpoint before invoking a bounded summary.
2. Run a tool-free compaction at the default summary budget and inspect the recorded summary request, reported usage and resulting checkpoint; reopen and continue the same session.
3. On a separate profile opt in to a larger `compaction_max_output_tokens`; test the configured provider cap lower than that allowance with the controlled peer, and continue using the resulting checkpoint.
4. Exercise refused, truncated, failed and interrupted summary responses on isolated copies, including missing reported usage and a token ceiling. Compare request counts, charges and the last usable checkpoint after reopening.
5. Exercise provider idle timeout and a full-run deadline using held controlled responses. Inspect status, journal and request counter before any operator continuation.
6. Compare the selected real model's actual long-session result and checkpoint evidence with the controlled limit observations; record distinct adapter, model and result for each lane.

### Expected results

1. Destination and limits are explicit, the original journal is preserved, and the eligible source and prior checkpoint are identifiable.
2. One bounded summary request has no tools, defaults to 1024 output tokens subject to a lower applicable provider cap, and only a useful validated summary becomes the selected checkpoint. Resume retains original history and recent anchors.
3. The configured allowance applies to manual and automatic summaries within the documented 1–8192 range; an existing lower provider cap wins. Values above 1024 use a version 3 reservation, and continuation validates the resulting checkpoint.
4. Unusable or interrupted summaries do not replace the last usable checkpoint or silently retry; reported usage is accounted for and missing usage remains unknown. Session token admission follows the configured ceiling and missing-usage policy.
5. Idle timeout and run deadline are distinct; a timed-out model POST is not automatically retried and the provider may already have accepted it. The operator inspects effects and the journal before continuing.
6. Model evidence and controlled failure results are separately attributable. A provider health check, a summary request or a fixture-only response is not proof of successful long-session work.

### Negative / recovery cases

- Reject invalid summary budgets and invalid auto-compaction thresholds without mutating history. Preserve and reopen the most recent valid checkpoint after a failed summary; do not weaken limits to claim success.

### Pass criteria

- Actual summary, continuation, bounded provider behavior, failure accounting and recovery are demonstrated with explicit controls and separate real-model evidence.

### Fail criteria

- An invalid or tool-using summary becomes a checkpoint, a provider cap is exceeded, a failed summary replaces valid state, usage is invented, or a timed-out POST is silently replayed.

### Blocked criteria

- A real model, approved hosted budget, eligible history, controlled protocol fixture or exact build with the advertised controls is unavailable.

### Evidence

- Redacted configuration, adapter and build IDs, counters, summary cap, checkpoint versions, outcome codes and fixture digests; exclude private content and credentials.

### Cleanup

- Stop the test runtime and controlled peer and delete only their isolated homes, histories and synthetic workspace after evidence is retained.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-BG-04: Preserve a corrected nine-link task across checkpoints

**User job:** Continue a detached multi-step task after a correction and repeated context checkpoints, preserving the corrected output without repeating completed tool work.

**Products:** Harness

**Role:** Fixture operator and independent reviewer.

**Human gate:** true (review the model destination, synthetic fixture and bounded cost before starting).

**Automation class:** cli

**Severity:** P1

**Variants:** local, provider

### Preconditions / fixtures

- Use the exact source build and its `tests/fixtures/background_continuity.py` fixture, a fresh private home and disposable synthetic nine-link workspace. Record the fixture revision, Harness binary digest, actual provider/model identity and summary allowance. Set `HARNESS_BASE_URL` to the explicitly approved Chat Completions destination; invoke `python3 tests/fixtures/background_continuity.py --binary /absolute/path/to/soulsteads-harness --model MODEL --summary-tokens 4096`. This fixture defaults to 4096 summary tokens; the ordinary Harness profile default is 1024. Use `--use-key` only for an explicitly authorized endpoint with `HARNESS_API_KEY` supplied privately; do not use a key for the local fixture.
- The hosted variant requires separate destination, data and cost authorization; a missing fixture, unsupported model or lack of approval is blocked, not a hosted pass. Capture independent ordered tool-attempt and checkpoint counts without retaining secret or user data.

### Steps

1. Review the fixture's synthetic inputs, expected corrected result, granted tools, request and summary limits. Preview the selected destination and confirm the output is absent.
2. Launch the real selected model with the documented fixture options and start the detached task. Observe its identity and the linked work before injecting the bounded correction at the fixture's intended boundary.
3. Track the correction's follow-up state and complete the task while collecting checkpoint, model and tool-attempt evidence from the owning journal and controlled fixture.
4. Require at least two validated checkpoints and let the initial task complete. Inspect its original journal prefix and count the actual tool attempts before continuation.
5. Read back the actual final output and compare it byte for byte with the corrected expected result; reconcile the ordered nine-link work and attempt counts against the fixture's independent expectations.
6. Start the fixture's tool-free continuation in a fresh process on the same session. Compare its exact readback, original journal prefix, task/run identity and completed tool effects. Report the exact model, fixture and lane separately.

### Expected results

1. Destination, budget, fixture and expected corrected output are fixed before execution; no preexisting output is mistaken for a result.
2. The worker runs against the selected actual model; the correction is addressed only to the intended live run at an eligible boundary.
3. The follow-up is reported injected only when supported by journal or request evidence, and actual checkpoints and tool attempts are individually counted.
4. At least two validated checkpoints are recorded in the completed first task, with its original journal prefix and ordered tool attempts available for comparison.
5. The actual final output exactly matches the corrected expected result; the nine-link evidence is complete and no completed tool operation was repeated.
6. The fresh continuation uses the same session and a new run, reads back the exact corrected value with zero tool attempts and preserves the original journal prefix and effect counts. Local and hosted records are independent; a scripted fixture response is not a live model pass.

### Negative / recovery cases

- An undelivered correction, fewer than two checkpoints, missing output, repeated tool operation or mismatched result is not a pass. Inspect and retain the bounded failure; do not reconstruct a result or silently rerun effects.

### Pass criteria

- The selected real model preserves the correction through at least two checkpoints and produces the exact verified result without repeating completed tools.

### Fail criteria

- A correction is lost or misattributed, the output is wrong, a completed tool effect repeats, the valid journal is replaced, or a fixture-only result is reported as live inference.

### Blocked criteria

- The named fixture or compatible build, approved actual model, reviewed provider destination, summary budget, required independent counters or reviewer is unavailable.

### Evidence

- Build and fixture identities, model and lane, redacted task/run and follow-up states, checkpoint count and versions, output digest, comparison outcome and ordered operation counts; no secrets, private file contents or provider addresses.

### Cleanup

- Stop only fixture workers and remove the isolated home and synthetic workspace once sanitized evidence is recorded.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
