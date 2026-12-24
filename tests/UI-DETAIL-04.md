---
type: "Soulsteads Test Case"
title: "UI-DETAIL-04: Attention queue consistency"
description: "Executable Soulsteads test case UI-DETAIL-04."
tags: ["soulsteads", "test-case", "27-detailed-ui-state-matrix", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "UI-DETAIL-04"
x-soulsteads-source: "journeys/27-detailed-ui-state-matrix.md"
x-soulsteads-phase: "27-detailed-ui-state-matrix"
x-soulsteads-order: 175
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["UI-DETAIL-03"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-DETAIL-04: Attention queue consistency

Source: [journeys/27-detailed-ui-state-matrix.md](../journeys/27-detailed-ui-state-matrix.md)

Depends on: [UI-DETAIL-03](UI-DETAIL-03.md)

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
