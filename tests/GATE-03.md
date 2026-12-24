---
type: "Soulsteads Test Case"
title: "GATE-03: Deny, expiry, revoke, upstream failure"
description: "Executable Soulsteads test case GATE-03."
tags: ["soulsteads", "test-case", "07-sensitive-external-action", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "GATE-03"
x-soulsteads-source: "journeys/07-sensitive-external-action.md"
x-soulsteads-phase: "07-sensitive-external-action"
x-soulsteads-order: 30
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["GATE-02"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# GATE-03: Deny, expiry, revoke, upstream failure

Source: [journeys/07-sensitive-external-action.md](../journeys/07-sensitive-external-action.md)

Depends on: [GATE-02](GATE-02.md)

**User job:** Recover from unsafe or failed operation.

### Steps

1. Deny approval.
2. Let approval expire.
3. Revoke worker key.
4. Force DNS/connect/TLS/oversize upstream failure.
5. Inspect audit/log/UI.

### Pass criteria

- Deny/expire/revoke states explicit.
- Failure category is safe and specific: dns_disallowed, connect, tls,
  redirect, oversize, contract, adapter, plugin.

### Fail criteria

- Empty 502 with no category.
- Audit shows success/policy admit but not failure reason.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
