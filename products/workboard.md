---
type: "Product Test Surface"
title: "Agent Workboard"
description: "Soulsteads test plan concept: Agent Workboard."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/workboard.md"
---

# Agent Workboard

Shared projects, issues, claims, evidence, review, Done.



## PRODUCT-WORKBOARD-BOARD-01: Create team workspace

**Related journey:** [BOARD-01](../tests/BOARD-01.md) (same user capability, independently scoped product check).

**User job:** Set up shared work.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard

**Role:** Team project owner registering worker and reviewer identities

**Severity:** P0

### Preconditions / fixtures

- Fresh actual Workboard isolated board, owner setup mode documented for exact build, TEAM project, Launch sprint and separate fixture worker/reviewer accounts. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Sign in as owner.
2. Create TEAM project.
3. Create Launch sprint.
4. Register worker/reviewer agents.
5. Issue separate keys.

### Expected results

1. The signed-in owner can open the project management actions for the fixture workspace.
2. The new TEAM project appears in the project selector and becomes the selected project with visible creation feedback.
3. The Launch sprint belongs to TEAM, appears in its sprint controls, and is selected or linked after creation.
4. The worker and reviewer appear as distinct registered agents with their assigned roles visible.
5. Separate keys are issued for the two fixture agents with documented scope and custody guidance, including the warning against sharing an owner key.

### Negative / recovery cases

- Cancel one registration or key issuance preview and confirm no record created; if unsupported UI registration use documented local operator handoff and label it. No owner key reuse.

### Pass criteria

- Project/sprint creation auto-selects and confirms.
- Agent registration/key issuance is UI-guided or clearly linked.
- Owner key sharing warning visible.

### Fail criteria

- Roster visible but registration/key issuance requires CLI discovery.
- Local-operator mode must be guessed.

### Blocked criteria

- Required actual Workboard service, supported enrollment or isolated actor roles unavailable; note source vs release gaps.

### Evidence

- Blank setup and project/sprint/roster screens, exact IDs, role-labeled redacted credential receipts and next action.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove only test board and identities after evidence, or retain fixture for BOARD-03.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WORKBOARD-BOARD-02: Create actionable issue

**Related journey:** [BOARD-02](../tests/BOARD-02.md) (same user capability, independently scoped product check).

**User job:** Give worker enough context to succeed.

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard

**Role:** Issue author and assigned worker on the fixture board

**Severity:** P0

### Preconditions / fixtures

- Actual Workboard disposable project, sprint and supported role fixture; issue titled QA release checklist, one short observable acceptance criterion. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open board as owner and identify create issue action; inspect visible fields and required labels before submitting
2. Enter title, description, concrete acceptance criterion, supported assignee/sprint/priority/labels/estimate/parent; record unsupported fields honestly
3. Leave required field incomplete once; verify actionable validation and entered values preserved
4. Correct and save once; record issue ID, board card, initial state and visible next actor
5. Open issue detail as supported assigned worker and verify exact criteria/assignee/sprint; refresh and compare persisted values
6. Filter board to the specified sprint and ensure same record is found
7. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. The create action opens the form with labeled required fields and the correct active project.
2. The form holds the entered title, description and acceptance criterion along with every supported assignment or planning field. Unsupported fields are recorded by name.
3. Validation identifies the missing field, keeps the entered values available, and creates no issue.
4. Saving after correction creates one issue with a stable ID, matching board card, initial state and visible next actor.
5. The assigned worker opens the same issue, sees the exact saved criterion and supported assignment fields, and sees them again after refresh.
6. The selected sprint filter returns the same issue ID, and its detail still shows the expected sprint.
7. A new Workboard session finds the original issue ID with its stored criterion and assignment. Any external agent handoff is evidenced separately.

### Negative / recovery cases

- Close the required-field warning, correct the missing criterion and save once. The corrected draft produces one board card, with the earlier entered description still present in its detail.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Core job instructions and next actor easy to identify
- Saved fields persist and card/detail agree on exact issue
- Validation preserves draft and save creates one visible issue
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- Missing required feedback, criteria/assignee/sprint buried or lost
- Unexpected initial status or duplicate issue without explanation
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Create form, validation and persisted card/detail screenshots, issue ID/criteria, worker view and filter result. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WORKBOARD-BOARD-03: Claim, work, evidence, review, Done

**Related journey:** [BOARD-03](../tests/BOARD-03.md) (same user capability, independently scoped product check).

**User job:** Complete shared job with independent review.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard

**Role:** Issue owner, assigned worker and independent reviewer

**Severity:** P0

### Preconditions / fixtures

- Actual isolated Workboard board and supported distinct worker/reviewer roles, issue with test acceptance criteria “report has three rows”; harmless report versions and known digests. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Owner moves issue to Ready.
2. Worker claims/starts.
3. Worker comments.
4. Worker submits evidence.
5. Reviewer requests changes.
6. Worker resubmits.
7. Reviewer approves.
8. Mark Done.

### Expected results

1. The issue moves to Ready and shows the worker's next allowed action.
2. The claim appears on the same issue with claimant, lease expiry and in-progress status.
3. The comment is attached to the claimed issue and shows the worker as its author.
4. The submitted evidence appears beside the acceptance criterion, with the reviewer identified as the next actor.
5. The requested changes and reviewer feedback are visible, with the next action back on the worker.
6. The revised evidence is associated with the same issue and returns it to review with the earlier request visible.
7. Approval records the reviewer decision and makes the documented Mark Done action available.
8. The issue appears in Done, clears its attention signal, and removes the completion action from the detail.

### Negative / recovery cases

- Reviewer requests specific correction; worker resubmits corrected artifact with original issue ID. Verify previous evidence persists and no duplicate issue or misleading Done state before actual review.

### Pass criteria

- Claim owner/lease expiry visible.
- Evidence and criteria shown together.
- Next actor updates at each step.
- Approved state shows primary Mark done.
- Done clears Needs attention/metrics and stale Mark done.

### Fail criteria

- No lease shown as confusing worker state.
- Approved issue still looks unfinished.
- Mark done remains after Done.
- Metrics count in-review/no-lease as agents at work.

### Blocked criteria

- Separate reviewer/worker identity, actual board, documented claim/review transition or evidence fixture unavailable; unsupported state explicit.

### Evidence

- Role-labeled screenshots at each transition, claim/lease where supported, exact issue and evidence digests, reviewer feedback and final state.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Archive only fixture issue after evidence; retain artifacts and review history until review complete.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WORKBOARD-BOARD-04: Evidence validation trap

**Related journey:** [BOARD-04](../tests/BOARD-04.md) (same user capability, independently scoped product check).

**User job:** Submit evidence without losing work.

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard

**Role:** Assigned submitter and independent evidence reviewer

**Severity:** P0

### Preconditions / fixtures

- Actual isolated Workboard issue In progress; fixture worker role and harmless evidence file with known digest. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open assigned issue and inspect required submission fields and next actor
2. Enter summary, first evidence reference and description; record values
3. Add extra evidence row but leave untouched, press submit once; observe either accepted valid payload or explicit field validation
4. If validation occurs, verify original values intact, correct or remove empty row and submit once
5. Open issue/reviewer view and compare evidence reference, summary and expected digest; verify workflow state and next actor
6. Reload issue and check no duplicate evidence or silent lost submission
7. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. The assigned issue identifies the submitter, the expected evidence fields and the next reviewer.
2. The form shows the entered summary and first evidence reference and description exactly as entered.
3. An untouched optional row is omitted from a successful submission, or the form focuses the invalid row with an actionable message.
4. After any validation error the earlier values remain visible. Correcting the extra row results in a single accepted submission.
5. The reviewer sees the stored summary, matching evidence reference and expected digest, with the issue in its review state.
6. After reload the issue has one submission with the same evidence and review state.
7. An independent reviewer reload confirms the same submission ID, evidence digest and issue state. Any external evidence hosting has its own availability result.

### Negative / recovery cases

- If a blank extra row triggers validation, remove that row and resubmit once. The saved record contains exactly the original filled reference and summary and advances to the reviewer.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Untouched optional blank row ignored or focused actionable validation
- Previously entered reference and summary survive error
- Exactly one expected submission and reviewer-visible evidence with correct state
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- Silent no-op or issue remains In progress without reason
- Evidence discarded, duplicate submission or wrong artifact/result
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Before/validation/corrected/reviewer screenshots, issue ID and evidence digest, status after reload. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WORKBOARD-BOARD-05: Board scale and mobile

**Related journey:** [BOARD-05](../tests/BOARD-05.md) (same user capability, independently scoped product check).

**User job:** Scan many issues and act from phone.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard

**Role:** Project member inspecting a populated desktop or mobile board

**Severity:** P2

### Preconditions / fixtures

- Actual Workboard fixture with at least 20 known harmless issues spanning supported statuses, known agent/sprint labels and long title; desktop and emulated 390x844 plus actual phone if authorized. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create issues in every status.
2. Filter by agent/type/sprint/open.
3. Jump to Done/In review.
4. Open issue detail on mobile.
5. Check last-synced time.

### Expected results

1. The dataset includes at least one distinguishable fixture issue in every documented status, in the intended column.
2. Agent, type, sprint and open-state filters return the expected records and counts for the prepared dataset.
3. The navigation control reaches Done and In Review and puts the correct lane and its cards in view.
4. Mobile detail opens the exact selected card, with readable content and the primary action in reach of normal scroll.
5. The last-synced label shows a local time with timezone or a relative age that identifies how fresh the board is.

### Negative / recovery cases

- Filter to no match then clear; confirm count and same known issue restored. Resize or fold, check issue action and observed last-sync state; no actual mobile claim from emulation.

### Pass criteria

- Jump control visible desktop/mobile.
- Scroll affordance clear; document does not overflow.
- Time is local with timezone or relative age.

### Fail criteria

- Columns cut off with no affordance.
- UTC time makes fresh data look stale.

### Blocked criteria

- Actual running board, supported fixture population, specific filter or physical device unavailable; classify each lane separately.

### Evidence

- Seed counts/IDs, status-column and jump captures, filters cleared/no match, detail on recorded viewport/device, sync timestamp.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove only seeded fixture if needed; preserve screenshots and count record.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
