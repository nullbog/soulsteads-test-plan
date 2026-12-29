---
type: "Soulsteads Test Case"
title: "HARN-GOAL-01: Review an enrolled goal worker and recover authority changes"
description: "Executable Soulsteads test case HARN-GOAL-01."
tags: ["soulsteads", "test-case", "35-harness-background", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-GOAL-01"
x-soulsteads-source: "journeys/35-harness-background.md"
x-soulsteads-phase: "35-harness-background"
x-soulsteads-order: 286
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness", "Agent Workboard"]
x-soulsteads-role: "Fixture goal operator, private tool reviewer and independent Workboard evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "provider"], "required_receipts": ["approved-model-destination-and-budget", "private-enrolled-workboard-goal", "independent-workboard-review", "held-goal-worker-review", "credential-and-profile-controls", "controlled-admission-and-workboard-restart", "independent-effect-counter", "stopped-restore-target"], "required_roles": ["operator", "tool-reviewer", "workboard-reviewer"], "required_build_keys": ["harness", "workboard", "model-runtime"], "variant_is_lane": true}
x-soulsteads-variants: ["local", "provider"]
---

# HARN-GOAL-01: Review an enrolled goal worker and recover authority changes

Source: [journeys/35-harness-background.md](../journeys/35-harness-background.md)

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
