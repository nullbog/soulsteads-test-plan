---
type: "Soulsteads Test Case"
title: "HARN-GOAL-02: Charge clean in-run goal checkpoints against the original limits"
description: "Executable Soulsteads test case HARN-GOAL-02."
tags: ["soulsteads", "test-case", "35-harness-background", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-GOAL-02"
x-soulsteads-source: "journeys/35-harness-background.md"
x-soulsteads-phase: "35-harness-background"
x-soulsteads-order: 286
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness", "Agent Workboard"]
x-soulsteads-role: "Goal operator, independent artifact/Workboard verifier and evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "provider"], "required_receipts": ["approved-model-destination-and-budget", "eligible-clean-goal-rounds", "independent-artifact-and-workboard-verification", "held-summary-control", "checkpoint-and-goal-charge-counter", "recovery-baseline"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "workboard", "model-runtime"], "variant_is_lane": true}
x-soulsteads-variants: ["local", "provider"]
---

# HARN-GOAL-02: Charge clean in-run goal checkpoints against the original limits

Source: [journeys/35-harness-background.md](../journeys/35-harness-background.md)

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
