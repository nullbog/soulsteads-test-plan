---
type: "Soulsteads Test Case"
title: "DOC-DETAIL-04: Migration guides"
description: "Executable Soulsteads test case DOC-DETAIL-04."
tags: ["soulsteads", "test-case", "28-docs-examples-and-support", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "DOC-DETAIL-04"
x-soulsteads-source: "journeys/28-docs-examples-and-support.md"
x-soulsteads-phase: "28-docs-examples-and-support"
x-soulsteads-order: 181
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["DOC-DETAIL-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# DOC-DETAIL-04: Migration guides

Source: [journeys/28-docs-examples-and-support.md](../journeys/28-docs-examples-and-support.md)

Depends on: [DOC-DETAIL-03](DOC-DETAIL-03.md)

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
