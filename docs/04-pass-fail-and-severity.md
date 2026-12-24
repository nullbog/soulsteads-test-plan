# Pass/fail and severity

## Pass

The user completes the job and understands identity, state, next action, evidence, and recovery without reading source code.

## Fail

The job cannot complete, primary action is hidden, state is misleading, credential/recovery is unclear, generated config is invalid, approval target is ambiguous, work is lost, or website/live behavior disagree.

## Blocked

A prerequisite is unavailable, such as Podman/image/PostgreSQL/model/public DNS. Blocked is not pass. Record the exact prerequisite and whether UI guidance explained it.

## Severity

- **P0:** Blocks first team job, invalid generated config, wrong-approval risk, privacy leak, lost work, false health/state.
- **P1:** Hidden primary action, unclear identity/role, missing recovery, misleading next actor, session loss without warning.
- **P2:** Extra steps, stale status, timezone confusion, duplicate labels, dense operator page, weak empty state.
- **P3:** Polish, wording, spacing, minor inconsistency.
