---
type: "Soulsteads Test Case"
title: "SEC-01: Secret handling"
description: "Executable Soulsteads test case SEC-01."
tags: ["soulsteads", "test-case", "security", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SEC-01"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "security"
x-soulsteads-order: 43
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MOB-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SEC-01: Secret handling

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

Depends on: [MOB-01](MOB-01.md)

**User job:** Handle secrets without leaking them.

### Steps

1. Issue keys, create vault, approve Gateway request, open Computer viewer.
2. Inspect URLs, screenshots, logs, audit, error messages.

### Pass criteria

- Secrets shown once/masked, never in URL/log/screenshot evidence.
- Owner/bootstrap/vault warnings stronger than worker key warnings.

### Fail criteria

- Secret in URL, audit, error, or shared evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
