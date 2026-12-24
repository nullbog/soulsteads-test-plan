---
type: "Soulsteads Test Case"
title: "SEC-04: Revocation and offboarding"
description: "Executable Soulsteads test case SEC-04."
tags: ["soulsteads", "test-case", "security", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SEC-04"
x-soulsteads-source: "journeys/13-security-and-abuse.md"
x-soulsteads-phase: "security"
x-soulsteads-order: 70
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["SEC-03"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SEC-04: Revocation and offboarding

Source: [journeys/13-security-and-abuse.md](../journeys/13-security-and-abuse.md)

Depends on: [SEC-03](SEC-03.md)

**User job:** Remove human/agent access completely

### Steps

1. Issue keys across Workboard/Gateway/Skillstore/Messaging
2. Revoke/remove identity
3. Retry old keys and sessions

### Pass criteria

- Old access denied everywhere
- Audit shows revocation

### Fail criteria

- Orphan key/session still works

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
