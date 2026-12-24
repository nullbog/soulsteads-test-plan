---
type: "Soulsteads Test Case"
title: "DOC-DETAIL-01: Executable docs examples"
description: "Executable Soulsteads test case DOC-DETAIL-01."
tags: ["soulsteads", "test-case", "28-docs-examples-and-support", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "DOC-DETAIL-01"
x-soulsteads-source: "journeys/28-docs-examples-and-support.md"
x-soulsteads-phase: "28-docs-examples-and-support"
x-soulsteads-order: 178
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# DOC-DETAIL-01: Executable docs examples

Source: [journeys/28-docs-examples-and-support.md](../journeys/28-docs-examples-and-support.md)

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
