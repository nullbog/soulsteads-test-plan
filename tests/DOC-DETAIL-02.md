---
type: "Soulsteads Test Case"
title: "DOC-DETAIL-02: Error message quality"
description: "Executable Soulsteads test case DOC-DETAIL-02."
tags: ["soulsteads", "test-case", "28-docs-examples-and-support", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "DOC-DETAIL-02"
x-soulsteads-source: "journeys/28-docs-examples-and-support.md"
x-soulsteads-phase: "28-docs-examples-and-support"
x-soulsteads-order: 179
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["DOC-DETAIL-01"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# DOC-DETAIL-02: Error message quality

Source: [journeys/28-docs-examples-and-support.md](../journeys/28-docs-examples-and-support.md)

Depends on: [DOC-DETAIL-01](DOC-DETAIL-01.md)

**User job:** Recover from failures

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Trigger common errors
2. Read message/next step
3. Follow recovery

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Cause/fix/next step named

### Fail criteria

- Raw stack/opaque code

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
