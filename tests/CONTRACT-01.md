---
type: "Soulsteads Test Case"
title: "CONTRACT-01: Workboard API/MCP contract"
description: "Executable Soulsteads test case CONTRACT-01."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-01"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 156
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-01: Workboard API/MCP contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

**User job:** Integrate safely

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Call read/write/claim/review operations
2. Send invalid/duplicate/unauthorized requests
3. Check audit/evidence

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Schema/auth/idempotency stable

### Fail criteria

- Silent mutation or schema drift

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
