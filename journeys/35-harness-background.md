---
type: "Test Journey"
title: "Harness background work, reviewed goals and long-session continuity"
description: "Qualify detached native tasks, scoped decisions, reviewed goal workers, recovery and bounded checkpoints on local and separately approved hosted models."
tags: ["soulsteads", "test-plan", "journeys", "harness", "background"]
timestamp: "2026-12-29T06:00:00Z"
x-soulsteads-path: "journeys/35-harness-background.md"
---

# Harness background work, reviewed goals and long-session continuity

Run the named variants independently. `local` uses an approved real local model. `provider` means a separately authorized hosted model and budget. The standalone question case uses separate Docker and rootless Podman variants with an authorized real local model. Record the exact Harness executable digest, revision, adapter, model and runtime or provider identity for each. Before dispatch, inspect the effective destination and grants offline. Use only synthetic data, a private Harness home and a disposable workspace. Hosted requests can incur charges and transmit prompts and approved tool results to the selected provider. An approved destination, test data and budget are prerequisites for execution. Controlled protocol fixtures establish error and timing behavior. The real model result needs separate evidence. Keep prompts, credentials, private paths and raw journals out of shared evidence.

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

1. Preview the selected destination and capabilities offline, then submit the synthetic prompt over standard input with `background start` and a non-sensitive label. Record the task ID and launch status.
2. Close the launcher and inspect `background list`, ordinary `status` and `wait --follow` from a new terminal using the same home. In the held control, let a short viewer wait expire before releasing the request.
3. Inspect the recorded session and run IDs, phases, model responses, usage reports and tool attempts. Compare ordinary status and list with private review/result views without publishing their contents.
4. Wait for terminal completion, retrieve `status --result` and read the owning session journal and actual fixture result. Compare the reported terminal status to the actual result and tool effects.
5. In a separate controlled oversized-reply run, compare bounded terminal-safe result and `result_truncated` with the complete private journal.
6. Reopen the home from a fresh process, inspect the same task and identify each model and evidence source; separate actual-model results from controlled fixture outcomes.

### Expected results

1. The preview shows the intended destination and effective grants without a provider request. `accepted` confirms the detached worker claimed its lease. For `unconfirmed`, the operator inspects the returned ID before submitting another task.
2. The worker continues after its launcher closes; list/status identify the task. A viewer timeout reports `wait_expired` without cancelling the still-active worker, and followed updates are separate observations.
3. Progress and accounting match the journal; ordinary list/status omit prompts, review details and replies, and missing usage is not treated as zero.
4. Terminal status and actual output or effects agree. A successful status lookup alone is not evidence of task completion or correctness.
5. Oversized result output is terminal-safe, bounded and marked truncated while the original remains in the private journal.
6. The same task remains inspectable after reconnecting; real and synthetic provider observations are distinctly identified.

### Negative / recovery cases

- Use a wrong home or task ID and confirm it cannot disclose another task. After an expired viewer wait, reconnect and finish the original run; do not start a duplicate.
- Use separate controls for a held launch-input reader, a held acknowledgement and a complete handoff with late readiness. The shared five-second handshake expires with the original ID and recovery guidance. Incomplete handoff causes zero dispatch. After a complete handoff, the worker can finish once under the same ID even after its acknowledgement reader closes. An initially absent receipt does not justify a duplicate launch.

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

## HARN-GOAL-01: Review an enrolled goal worker and recover authority changes

**User job:** Review and decide on exact file actions while an enrolled Workboard goal advances, then recover a stopped worker without repeating a decision or effect.

**Products:** Harness, Agent Workboard

**Role:** Fixture goal operator, private tool reviewer and independent Workboard evidence reviewer.

**Human gate:** true (authorize the model destination and budget, each exact file operation, and independent Workboard acceptance).

**Automation class:** cli

**Severity:** P0

**Variants:** local, provider

### Preconditions / fixtures

- Use a matching native Harness build, disposable Workboard with distinct worker and reviewer identities, an existing waiting goal, the original private Harness home and an explicit test workspace. Use a reviewed local model or a separately authorized hosted model and budget. The worker grants only scoped file tools, using `ask` for each tool in the main case. Keep profile, credentials and session home outside the tool workspace.
- Prepare a synthetic file baseline, a distinct denied output, expected approved output, and independent request, evidence and file-effect counters. Keep a separate held fixture for competing decisions, worker loss and credential refusal. Use the [worker guide](https://github.com/soulsteads/soulsteads-agent-harness/blob/feat/integrated-runtime-20261229/docs/WORKBOARD-GOALS.md#review-a-workers-file-requests).

### Steps

1. Enroll the waiting session using `goal-worker enroll SESSION` and inspect `goal-worker status SESSION`. Try `goal-worker run SESSION` without `--review` against the ask-only profile. Verify that enrollment, status and the refused launch leave the provider counter unchanged.
2. Explicitly launch `goal-worker run SESSION --review` and let the planned Workboard signal make the goal eligible. From a second private terminal use `goal-worker review SESSION` to inspect the exact pending operation, session, goal, run, attempt and request. Confirm the expected output is still absent.
3. Test an unrelated session or stale request and deny the intended denied proposal with `goal-worker deny SESSION REQUEST`. For a fresh expected proposal, use `goal-worker approve SESSION REQUEST` after review. Try a competing or repeated decision for that same request, then compare journal decisions and actual file bytes.
4. Keep the independent Workboard acceptance pending after the local operation. Inspect the worker and objective status, then complete the authorized independent review. Compare the final goal disposition against the actual result and Workboard evidence.
5. In isolated branches, hold a pending review while changing the profile or replacing the workspace at the same path. Attempt the old decision and a fresh worker admission. Separately, remove or revoke the disposable provider credential; inspect the offline state and ensure that a refused provider or Workboard read cannot advance the goal. For a permitted key rotation at the original destination, record the actual acceptance or refusal and verify credential scope without using secret equality as goal identity.
6. On a held fixture, exercise pause and drain with an admitted review, then test cancellation and worker loss in separate runs. Inspect journal and file state before resuming a clean worker or reconciling uncertain effects. Check a stopped backup restored to a different canonical home, and cancel a copy restored at the original path before running any supervisor.
7. In a separate controlled fixture, hold the worker admission lock before the worker publishes an offer. Run `goal-worker review SESSION`. Compare the offer file, model request count and workspace with the baseline before releasing the lock.
8. Publish an offer, stop its worker before deciding, and attempt to read and approve that stale request. On restart, have the Workboard fixture return a goal still in review, followed by HTTP 503 on the next read. Inspect the offer, journal, request sequence, model counter and file. Reproduce these controls with `cargo test --locked --test goal_boundary worker_reviews::` in the matching Harness checkout.

### Expected results

1. Enrollment grants no work by itself and ordinary status is offline. An ask-only worker requires `--review`. In a mixed-grant no-review control, an `ask` operation is denied rather than granted implicitly.
2. The explicitly launched runner publishes a complete private review bound to its live lease, exact goal, run and attempt. The file is unchanged before the particular decision.
3. Only one decision is accepted for each exact request. The denial produces zero effects, the approval produces the expected single effect, and a submitted decision remains distinguishable from the recorded tool result.
4. A model claim, approval receipt or worker exit does not mark the goal verified. The final state agrees with independent Workboard evidence and actual file readback.
5. An old decision cannot be used against changed profile/workspace authority or another attempt. A missing credential or real authentication refusal does not become successful work or broaden authority. Offline status stays inspectable. An authorized key rotation is reported separately from a change to destination, model, grants or profile.
6. Pause and drain stop admissions while allowing an admitted review to finish. Cancellation and lost runners invalidate pending decisions; unknown effects require explicit reconciliation. A clean restart retains the original identity and budgets without replay. Moved restores remain inspection-only and an armed restored copy is cancelled before any dispatch.
7. The poll reports `no pending review` while the admission lock is held. It creates no offer, makes no additional model request and leaves the workspace unchanged.
8. The stopped worker's offer cannot be read or approved. Restart reports the still-waiting goal and then unavailable evidence, removes the stale offer, records the attempt as `not_executed` without a tool attempt, and makes no new model request or file write.

### Negative / recovery cases

- Use a controlled undisplayable proposal, a reused code after worker loss and a workspace replaced at the same path. Verify zero unintended executions. Recover only from a disclosed, reconciled state. Keep fixture worker, provider and Workboard refusal evidence separate from the exact real-model result.

### Pass criteria

- Exact reviewed decisions, independent goal acceptance, refusal of changed authority and safe recovery are demonstrated on the selected real provider lane and its separate controls.

### Fail criteria

- A stale code executes, a review is abbreviated into authorization, a missing credential advances the goal, a restore admits unintended work, or an earlier tool operation repeats.

### Blocked criteria

- A review-capable build, matching private enrolled goal, authorized model/budget, independent reviewer, held fixture or controlled restore is unavailable.

### Evidence

- Harness and Workboard revisions, provider model and adapter identity, redacted goal/run/attempt relationships, refusal and recovery statuses, independent counters, expected file digest and verified Workboard observation. Keep secrets, private review details, full journals and request codes out of shared records.

### Cleanup

- Stop the fixture worker or supervisor, revoke disposable roles and keys, and remove only isolated Workboard, state, workspace and restore data once sanitized evidence is reviewed.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-GOAL-02: Charge clean in-run goal checkpoints against the original limits

**User job:** Continue a long goal past an eligible clean tool round using one bounded checkpoint, with authoritative verification and safe recovery when a summary fails or is interrupted.

**Products:** Harness, Agent Workboard

**Role:** Goal operator, independent artifact/Workboard verifier and evidence reviewer.

**Human gate:** true (authorize the real model destination, synthetic input, runtime deadline and summary/working request budget).

**Automation class:** cli

**Severity:** P0

**Variants:** local, provider

### Preconditions / fixtures

- For the selected real local or separately approved hosted lane, use one disposable Workboard goal and one local-artifact goal with a fixed expected digest. Keep independent verification separate. Use supported Chat Completions for the initial run; team goals and encrypted Responses replay are incompatible with goal checkpoints. Capture the exact build, adapter, served model, context and effective limits.
- Seed linked synthetic evidence that needs several complete file-tool rounds and preserves a distinct expected output. Use separate disposable histories for the no-opt-in run, lower caps, credential/profile changes and controlled timeout/termination. Review the matching Harness source fixture `tests/goal_checkpoints.rs` for deterministic controls and keep its results distinct from real inference.

### Steps

1. Verify invalid `[goal.checkpoints]` bounds offline. Compare a goal without that table and one with `trigger_bytes = 4096` and `max_output_tokens = 3072` under a larger nonzero context-byte limit. Enable ordinary auto-compaction in the no-opt-in control. Attempt manual `context compact` on the goal and inspect a resumed goal before its first eligible clean round.
2. Run the real model through clean completed file rounds until the goal trigger is crossed. Inspect the same journal's model-request reservation, checkpoint start and selected summary. Compare the wire request count, offered tools, effective output allowance and deadline to the approved limits.
3. Continue the same run using the selected checkpoint. Verify the exact persisted output, unchanged historical prefix, reviewed Workboard evidence or expected artifact hash, and independent tool count. Use a counterfactual summary that claims success while the independent evidence fails.
4. Repeat with a controlled lower provider cap, one working request left, exhausted tracked tokens, a held unfinished call or open effect, and an expiring deadline in separate branches. Introduce malformed, refused, tool-using and truncated summaries. Compare charged request ordinals, reported usage and the last usable checkpoint.
5. Terminate the owned fixture process after the summary reservation and dispatch but before its response. Examine the result and the retained journal before explicit recovery. Attempt resumption with a changed checkpoint policy, provider destination or invalid credential in separate test copies. Restore the authorized profile and only continue a reconciled goal with sufficient original budget.
6. Compare local and separately authorized hosted long-work records using the actual reported model and its measured result. Record which branches used real requests and which used controlled protocol failures. Reconcile the final goal state and remaining budget independently from the number of completed checkpoint replies.

### Expected results

1. The trigger is at least 4096 bytes and below a configured nonzero `max_context_bytes`. Output allowance is 1–8192 tokens and invalid settings send no request. Ordinary auto-compaction and manual compaction cannot charge a goal checkpoint. No preflight or resume prologue sends a goal summary.
2. A tool-free summary is sent only after a complete eligible in-run tool round, with no unanswered or unresolved work. One ordinary goal model request is durably reserved before summary dispatch, leaving budget for at least one working request. The effective allowance honors lower applicable caps and the summary stays within the original deadline.
3. Validated summary selection retains the authoritative inputs, recent exchanges and original journal prefix. The file and independent verification determine success. A plausible or completed summary cannot verify the goal, authorize an operation or repeat an old effect.
4. Ineligible caps, insufficient request or token capacity, pending work and expired time block the summary. Dispatched failures retain their reservation and recorded usage; missing usage remains unknown. Malformed or tool-using replies never replace the previous checkpoint or execute a tool. Failed coverage is not automatically retried.
5. The unfinished charged request stays in the journal after interruption. Automatic goal checkpoints suspend after an unfinished attempt or repeated failures. Changed checkpoint policy or bound destination cannot silently resume under the old goal; a credential refusal cannot widen access. Explicit recovery preserves the original deadline, counters and written artifact without replaying prior work.
6. Each qualified real-model lane has its own completion, verified output, checkpoint ledger and scope. Unsupported or unauthorized hosted execution remains blocked even if the local model and deterministic controls finish successfully.

### Negative / recovery cases

- Verify that rejected settings, manual compaction, a summary proposal containing a file tool, and a lost response after a charged reservation cannot grant effects or refresh budgets. Preserve the last valid checkpoint and inspect external effects before a deliberate recovery.

### Pass criteria

- The selected actual model completes the long goal with a validated in-run checkpoint and independently verified result. Separate controls establish exactly charged reservations, deadline and token enforcement, failed-summary handling and non-replaying recovery.

### Fail criteria

- A manual/preflight or uncharged goal summary goes out, summaries execute tools or verify a goal, missing usage becomes zero, original limits reset, or recovery repeats a completed effect.

### Blocked criteria

- The exact checkpoint-capable build, eligible fixtures, approved model and destination, independent verification, controlled hold or required evidence are unavailable. A fixture-only result leaves live qualification pending.

### Evidence

- Build/destination identity, exact model and lane, redacted goal/run/checkpoint relationships, reservation and dispatch counts, effective limits, response statuses, before/after budget and history comparisons, and actual output digest. Exclude private content, secrets, and raw provider traffic.

### Cleanup

- Stop the goal workers and controlled providers, revoke disposable role keys and erase only isolated histories, workspace files and backed-up fixture state after reviewing sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-BG-05: Answer an opted-in operator question through standalone container exec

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
