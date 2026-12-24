---
type: "Test Journey"
title: "Contracts and protocols"
description: "Soulsteads test plan concept: Contracts and protocols."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:10:00Z"
x-soulsteads-path: "journeys/25-contracts-and-protocols.md"
---

# Contracts and protocols

## CONTRACT-01: Workboard API/MCP contract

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

## CONTRACT-02: Forge workflow contract

**User job:** Schedule reliably

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Import/run/pause/resume workflow
2. Fail a step and retry
3. Check receipt/checkpoint

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Deterministic receipt/recovery

### Fail criteria

- Lost run state

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CONTRACT-03: Gateway policy contract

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

## CONTRACT-04: Skillstore package contract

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

## CONTRACT-05: Router provider contract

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

## CONTRACT-06: Harness MCP/A2A/ACP contract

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

## CONTRACT-07: Messaging connector contract

**User job:** Bridge chat safely

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Map identity/channel
2. Send/receive/approve
3. Simulate delivery failure

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Delivery state truthful

### Fail criteria

- Lost/duplicated message

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CONTRACT-08: Manager inventory contract

**User job:** Operate suite truthfully

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Register resources/apps
2. Break health/app URL
3. Repair and recheck

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Health states consistent

### Fail criteria

- Green but broken

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
