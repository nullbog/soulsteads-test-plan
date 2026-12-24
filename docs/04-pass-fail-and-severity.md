---
type: "Test Plan Document"
title: "Pass/fail and severity"
description: "Soulsteads test plan concept: Pass/fail and severity."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/04-pass-fail-and-severity.md"
---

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

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
