---
type: "Soulsteads Test Case"
title: "UI-DETAIL-06: Visual regression and theme"
description: "Executable Soulsteads test case UI-DETAIL-06."
tags: ["soulsteads", "test-case", "27-detailed-ui-state-matrix", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "UI-DETAIL-06"
x-soulsteads-source: "journeys/27-detailed-ui-state-matrix.md"
x-soulsteads-phase: "27-detailed-ui-state-matrix"
x-soulsteads-order: 177
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["UI-DETAIL-05"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-DETAIL-06: Visual regression and theme

Source: [journeys/27-detailed-ui-state-matrix.md](../journeys/27-detailed-ui-state-matrix.md)

Depends on: [UI-DETAIL-05](UI-DETAIL-05.md)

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
