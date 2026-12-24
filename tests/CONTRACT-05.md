---
type: "Soulsteads Test Case"
title: "CONTRACT-05: Router provider contract"
description: "Executable Soulsteads test case CONTRACT-05."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-05"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 160
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["CONTRACT-04"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-05: Router provider contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-04](CONTRACT-04.md)

**User job:** Route models predictably

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Add text/tool/vision aliases
2. Send capability mismatch
3. Check health/failover

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Plain capability errors

### Fail criteria

- Opaque provider failure

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
