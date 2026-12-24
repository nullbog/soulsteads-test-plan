---
type: "Test Journey"
title: "Detailed UI state matrix"
description: "Soulsteads test plan concept: Detailed UI state matrix."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:10:00Z"
x-soulsteads-path: "journeys/27-detailed-ui-state-matrix.md"
---

# Detailed UI state matrix

## UI-DETAIL-01: Empty loading error success states

**User job:** Understand every screen

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Open each product empty
2. Force loading/error/success
3. Recover

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Next action in every state

### Fail criteria

- Dead-end screen

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-DETAIL-02: Long content and dense data

**User job:** Work at scale

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Seed long names/issues/skills/runs
2. Search/filter/paginate
3. Resize/mobile

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- No overlap/data loss

### Fail criteria

- Truncation hides action

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-DETAIL-03: Forms validation and recovery

**User job:** Fix mistakes

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Submit invalid/duplicate/stale forms
2. Reload/back
3. Correct and resubmit

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Field errors/recovery

### Fail criteria

- Lost input/opaque error

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-DETAIL-04: Attention queue consistency

**User job:** See what needs humans

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Create approvals/blockers/failures across products
2. Open Manager attention
3. Resolve

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- One truthful queue

### Fail criteria

- Hidden/stale attention

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-DETAIL-05: Navigation and deep links

**User job:** Share exact state

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Deep-link issue/run/skill/app
2. Sign out/in
3. Open as observer/outsider

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Permission-aware landing

### Fail criteria

- Wrong identity/state

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-DETAIL-06: Visual regression and theme

**User job:** Keep UI coherent

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Capture desktop/mobile/light/dark
2. Compare baseline
3. Check focus/contrast

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- No regression

### Fail criteria

- Unreadable/inconsistent UI

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
