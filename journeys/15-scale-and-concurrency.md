---
type: "Test Journey"
title: "Scale and concurrency"
description: "Soulsteads test plan concept: Scale and concurrency."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/15-scale-and-concurrency.md"
---

# Scale and concurrency

## SCALE-01: Many issues/runs/approvals

**User job:** Scan real team volume

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard, Forge, Gateway

**Role:** Operator of a bounded populated fixture

**Severity:** P1

### Preconditions / fixtures

- Disposable instances seeded through supported fixtures with at least 100 harmless records, distinct titles/IDs; Manager and native product surfaces assessed independently.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record fixture dataset size, exact product build, hardware and actual count available to selected role.
2. Open board/catalog/activity and identify page/list total, search and filters without modifying records.
3. Search a known exact record and a known absent fixture label; compare results with seeded data.
4. Change supported filters, sort and page or jump controls, then clear them and confirm total returns.
5. Repeat on narrow viewport and authorized physical phone when available; inspect long title wrapping, reachability and clear empty results.

### Expected results

1. The reference counts distinguish total seeded records from those visible to the selected identity on this build and machine.
2. The product shows the role's correct total and initial page. Search and filter controls are reachable without opening an edit form.
3. The known identifier resolves to exactly the seeded record. The absent label produces a clear empty result with a way to reset.
4. Filters return the predicted subset. Traversing pages in stable order neither skips nor repeats IDs. Clearing filters restores the original visible count.
5. Long names wrap or expand without covering controls. The user can clear an empty search and reach the next page on each recorded device.

### Negative / recovery cases

- Filter the last page down to a single item and then clear the filter. The original count returns and the same object is discoverable by ID.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Counts, filters and queried IDs agree with fixture
- Primary action and record distinction remain reachable on desktop and mobile
- No-match result is different from empty dataset and pagination state is understandable

### Fail criteria

- Missing/duplicate rows, misleading totals or truncated identities prevent selection
- Narrow layout hides essential controls or becomes unusable
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Fixture seed manifest/count, query expected/observed table, desktop/mobile viewport and result screenshots.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SCALE-02: Long-running job

**User job:** Monitor work over hours

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Forge, Messaging

**Role:** Long-running fixture job owner

**Severity:** P1

### Preconditions / fixtures

- Actual supported agent or Forge workflow using predetermined benign local steps, visible progress and defined bounded test duration; no outside effects.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Start known-duration fixture job and record run/session identity, expected stages and start time.
2. Observe progress, current owner or known waiting state across multiple intervals without repeatedly prompting.
3. Close/reload UI or briefly disconnect only test client; reopen same task and verify state continuity or documented recovery.
4. On separate fixture run use ordinary cancel control with explicit permission; observe final state and determine what completed before cancel.
5. Allow baseline run to finish and verify actual result, receipt and durable history; repeat phone status view where available.

### Expected results

1. The initial record has one durable ID, a start time and the expected first stage.
2. Progress, owner or waiting reason remains visible between observations. Repeated inspection creates no extra run.
3. Reopening resolves the same job, with completed stages retained and a current state or an explicit recovery action.
4. The cancellation receipt belongs to the separate run. Its history distinguishes completed effects from stages that never started.
5. The baseline run reaches its expected terminal state exactly once. Its artifact and receipt remain accessible after refresh and show the same ID on each tested device.

### Negative / recovery cases

- Reload during a known slow step. The UI reconnects to the original run and shows the eventual outcome without submitting a second job.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Task identity and last update or explicit unknown state visible over duration
- Reconnect does not duplicate task or lose accessible evidence within documented persistence contract
- Cancel outcome and completed outcome separately proven, with partial work labelled

### Fail criteria

- Stalled task looks complete or no state/recovery shown
- Unsafe/unexplained cancellation, duplicate job or missing result
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Progress timestamps, run IDs, sample physical/emulated mobile state, reconnect and cancel receipts, final local report.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SCALE-03: Concurrent editors/agents

**User job:** Avoid lost updates

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard, Manager, Messaging

**Role:** Two independent editors of the same fixture

**Severity:** P0

### Preconditions / fixtures

- Disposable editable issue/policy/skill where versioned edits or multi-editor behavior actually supported; two explicitly authorized test editors.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record common initial fixture revision and exact editable fields; open it under both test identities.
2. Have first editor make a harmless labelled change and verify saved record and resulting revision.
3. Have second editor use ordinary save workflow from their previously opened form with a separate harmless value.
4. Inspect whether conflict, refresh requirement or merge behavior is clearly communicated; follow supported correction.
5. Reopen object and independently compare final values and history against intended agreed changes.

### Expected results

1. Both editors see the same object and revision, with the expected permissions on the chosen fields.
2. The first value persists with a new revision, actor and time.
3. The second save preserves the first change or explicitly identifies a conflict before accepting a replacement.
4. The second editor can inspect the newer state and choose a supported correction. A merge shows which values will be retained.
5. The final record matches the agreed field values and history attributes both edits or the rejected attempt correctly.

### Negative / recovery cases

- Save two edits from the same baseline. The later editor sees the updated revision or a conflict, and an unrelated field from the first edit survives.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Concurrent editing behavior is explicit and attributable
- Conflict correction or documented merge preserves agreed values without silently discarding prior work
- Final revision, identity and audit state agree

### Fail criteria

- Silent overwrite or unexpected loss of another edit
- Wrong account attribution, misleading save confirmation or stuck conflict with no guidance
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Initial/final revision IDs, two labelled proposed edits, UI conflict/merge/recovery and final record.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
