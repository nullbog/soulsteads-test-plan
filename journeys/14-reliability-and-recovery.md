---
type: "Test Journey"
title: "Reliability and recovery"
description: "Soulsteads test plan concept: Reliability and recovery."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/14-reliability-and-recovery.md"
---

# Reliability and recovery

## REL-01: Service down and stale state

**User job:** Know what is broken and what is safe

### Steps

1. Stop Workboard/Forge/Gateway/Router during journey
2. Refresh Manager/native apps
3. Restore service

### Pass criteria

- Stale/disconnected labeled
- Recovery resumes without duplicate effect

### Fail criteria

- Stale data looks fresh or retry duplicates action

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## REL-02: Model/tool failure

**User job:** Recover from model timeout/tool error

### Steps

1. Use mock model timeout/error/tool failure
2. Retry/resume/cancel
3. Inspect session/board evidence

### Pass criteria

- Failure owner/next step clear
- Partial work preserved

### Fail criteria

- Silent hang or lost evidence

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## REL-03: Claim lease expiry

**User job:** Recover abandoned work

### Steps

1. Claim issue
2. Let lease expire or kill worker
3. Reassign/reclaim

### Pass criteria

- Lease state visible
- Safe reclaim path

### Fail criteria

- Work stuck with no owner

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## REL-04: Duplicate trigger/idempotency

**User job:** Avoid duplicate jobs/actions

### Steps

1. Send duplicate Forge/Gateway/Workboard triggers
2. Inspect runs/issues/receipts

### Pass criteria

- Duplicate detected or safely idempotent

### Fail criteria

- Duplicate external action

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
