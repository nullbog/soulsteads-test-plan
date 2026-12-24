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

### Steps

1. Sign in as owner.
2. Create TEAM project.
3. Create Launch sprint.
4. Register worker/reviewer agents.
5. Issue separate keys.

### Pass criteria

- Project/sprint creation auto-selects and confirms.
- Agent registration/key issuance is UI-guided or clearly linked.
- Owner key sharing warning visible.

### Fail criteria

- Roster visible but registration/key issuance requires CLI discovery.
- Local-operator mode must be guessed.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WORKBOARD-BOARD-02: Create actionable issue

**Related journey:** [BOARD-02](../tests/BOARD-02.md) (same user capability, independently scoped product check).

**User job:** Give worker enough context to succeed.

### Steps

1. Create issue with title, description, acceptance criteria, assignee,
   sprint, priority, labels, estimate, parent.
2. Save and reopen.
3. Check card and detail.

### Pass criteria

- Core fields visible without opening More details.
- Criteria/assignee/sprint persist.
- Next actor clear.

### Fail criteria

- Acceptance criteria/assignee/sprint buried.
- Issue starts in unexpected state without explanation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WORKBOARD-BOARD-03: Claim, work, evidence, review, Done

**Related journey:** [BOARD-03](../tests/BOARD-03.md) (same user capability, independently scoped product check).

**User job:** Complete shared job with independent review.

### Steps

1. Owner moves issue to Ready.
2. Worker claims/starts.
3. Worker comments.
4. Worker submits evidence.
5. Reviewer requests changes.
6. Worker resubmits.
7. Reviewer approves.
8. Mark Done.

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

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WORKBOARD-BOARD-04: Evidence validation trap

**Related journey:** [BOARD-04](../tests/BOARD-04.md) (same user capability, independently scoped product check).

**User job:** Submit evidence without losing work.

### Steps

1. Fill summary, evidence reference, evidence summary.
2. Click Add evidence reference.
3. Submit with extra row empty.

### Pass criteria

- Untouched extra row ignored or validation focuses it.
- Filled evidence preserved.

### Fail criteria

- Submit appears to do nothing.
- Issue stays In progress with no inline error.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WORKBOARD-BOARD-05: Board scale and mobile

**Related journey:** [BOARD-05](../tests/BOARD-05.md) (same user capability, independently scoped product check).

**User job:** Scan many issues and act from phone.

### Steps

1. Create issues in every status.
2. Filter by agent/type/sprint/open.
3. Jump to Done/In review.
4. Open issue detail on mobile.
5. Check last-synced time.

### Pass criteria

- Jump control visible desktop/mobile.
- Scroll affordance clear; document does not overflow.
- Time is local with timezone or relative age.

### Fail criteria

- Columns cut off with no affordance.
- UTC time makes fresh data look stale.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
