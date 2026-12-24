---
type: "Soulsteads Test Case"
title: "SEC-05: Secret redaction"
description: "Executable Soulsteads test case SEC-05."
tags: ["soulsteads", "test-case", "security", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SEC-05"
x-soulsteads-source: "journeys/13-security-and-abuse.md"
x-soulsteads-phase: "security"
x-soulsteads-order: 71
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["SEC-04"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SEC-05: Secret redaction

Source: [journeys/13-security-and-abuse.md](../journeys/13-security-and-abuse.md)

Depends on: [SEC-04](SEC-04.md)

**User job:** Keep secrets out of evidence

### Steps

1. Trigger errors, approvals, audit export, screenshots, logs
2. Search evidence for keys/tokens/passwords

### Pass criteria

- Secrets redacted or absent
- Failure category still useful

### Fail criteria

- Secret appears in URL/log/UI/export

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
