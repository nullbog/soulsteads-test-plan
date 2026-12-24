---
type: "Test Plan Document"
title: "Reliability and recovery"
description: "Soulsteads test plan concept: Reliability and recovery."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/11-reliability-and-recovery.md"
---

# Reliability and recovery

Test failure as a user journey, not only as an error code.

## Failure modes

- Service down, wrong port, stale data, disconnected live updates.
- Model timeout, tool failure, capability mismatch, rate limit.
- Approval expires, reviewer unavailable, claim lease expires.
- Database locked/corrupt, backup restore, upgrade rollback.
- Browser reload, session expiry, mobile interruption.
- Clock/timezone mismatch, schedule catch-up, duplicate trigger.

## Recovery proof

Every failure should answer: what happened, what is safe to retry, what already took effect, who owns next step, and where evidence lives.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
