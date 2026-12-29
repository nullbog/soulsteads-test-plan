---
type: "Soulsteads Test Case"
title: "PRODUCT-WORKBOARD-BOARD-03: Claim, work, evidence, review, Done"
description: "Executable Soulsteads test case PRODUCT-WORKBOARD-BOARD-03."
tags: ["soulsteads", "test-case", "workboard", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WORKBOARD-BOARD-03"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 212
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-WORKBOARD-BOARD-02"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Workboard"]
x-soulsteads-role: "Issue owner, assigned worker and independent reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WORKBOARD-BOARD-03: Claim, work, evidence, review, Done

Source: [products/workboard.md](../products/workboard.md)

Depends on: [PRODUCT-WORKBOARD-BOARD-02](PRODUCT-WORKBOARD-BOARD-02.md)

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
