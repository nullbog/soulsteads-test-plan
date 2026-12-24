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
