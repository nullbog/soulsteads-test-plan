---
type: "Soulsteads Test Case"
title: "CONTRACT-04: Skillstore package contract"
description: "Executable Soulsteads test case CONTRACT-04."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-04"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 159
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["CONTRACT-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-04: Skillstore package contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-03](CONTRACT-03.md)

**User job:** Adopt reviewed skills

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Submit invalid/valid package
2. Review/approve/install/rollback
3. Check receipt

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Validation/review/rollback clear

### Fail criteria

- Unreviewed install

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
