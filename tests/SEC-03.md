---
type: "Soulsteads Test Case"
title: "SEC-03: Approval replay and expiry"
description: "Executable Soulsteads test case SEC-03."
tags: ["soulsteads", "test-case", "security", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SEC-03"
x-soulsteads-source: "journeys/13-security-and-abuse.md"
x-soulsteads-phase: "security"
x-soulsteads-order: 69
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["SEC-02"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SEC-03: Approval replay and expiry

Source: [journeys/13-security-and-abuse.md](../journeys/13-security-and-abuse.md)

Depends on: [SEC-02](SEC-02.md)

**User job:** Ensure approval is exact, one-use, and time-bound

### Steps

1. Create approval
2. Approve exact request and resubmit
3. Replay same approval
4. Wait expiry and resubmit

### Pass criteria

- First exact use succeeds or fails upstream with category
- Replay/expired denied with reason

### Fail criteria

- Approval reusable or expiry unclear

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
