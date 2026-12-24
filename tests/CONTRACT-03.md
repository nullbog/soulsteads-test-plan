---
type: "Soulsteads Test Case"
title: "CONTRACT-03: Gateway policy contract"
description: "Executable Soulsteads test case CONTRACT-03."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-03"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 158
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["CONTRACT-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-03: Gateway policy contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-02](CONTRACT-02.md)

**User job:** Approve exact actions

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Issue scoped key
2. Request/approve/deny/expire action
3. Replay approved request

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Exact-match only
- Replay denied

### Fail criteria

- Approval widening

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
