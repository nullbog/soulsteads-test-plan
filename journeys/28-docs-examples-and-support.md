---
type: "Test Journey"
title: "Docs examples and support"
description: "Soulsteads test plan concept: Docs examples and support."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:10:00Z"
x-soulsteads-path: "journeys/28-docs-examples-and-support.md"
---

# Docs examples and support

## DOC-DETAIL-01: Executable docs examples

**User job:** Copy commands that work

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Run README/quickstart commands clean
2. Check outputs/links
3. Compare release/main

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Examples pass verbatim

### Fail criteria

- Stale command/output

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## DOC-DETAIL-02: Error message quality

**User job:** Recover from failures

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Trigger common errors
2. Read message/next step
3. Follow recovery

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Cause/fix/next step named

### Fail criteria

- Raw stack/opaque code

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## DOC-DETAIL-03: Support diagnostic handoff

**User job:** Get help safely

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Generate diagnostics
2. Redact secrets
3. Attach to issue template

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Useful redacted bundle

### Fail criteria

- Secret leak

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## DOC-DETAIL-04: Migration guides

**User job:** Move from Hermes/OpenClaw/manual

### Preconditions / fixtures

- Disposable state, recorded builds, worker/reviewer/observer/outsider identities where relevant.
- Evidence directory and cleanup plan named before execution.

### Steps

1. Follow migration recipe
2. Import skills/memory/config where supported
3. Verify job

### Negative / recovery cases

- Invalid input, expired/revoked credential, interrupted operation, retry/idempotency, and cleanup are checked where applicable.

### Pass criteria

- Honest limits
- Working job

### Fail criteria

- False compatibility claim

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
