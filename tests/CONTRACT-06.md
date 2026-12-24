---
type: "Soulsteads Test Case"
title: "CONTRACT-06: Harness MCP/A2A/ACP contract"
description: "Executable Soulsteads test case CONTRACT-06."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-06"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 161
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["CONTRACT-05"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-06: Harness MCP/A2A/ACP contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-05](CONTRACT-05.md)

**User job:** Compose agents

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Connect MCP tools
2. Delegate A2A peer
3. Call ACP session
4. Revoke tool

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Scoped tools/revocation

### Fail criteria

- Privilege leak

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
