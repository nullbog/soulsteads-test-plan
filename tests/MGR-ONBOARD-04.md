---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-04: Service install success"
description: "Executable Soulsteads test case MGR-ONBOARD-04."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-04"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 104
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-04: Service install success

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-03](MGR-ONBOARD-03.md)

**User job:** Install and start private console

### Steps

1. Run service installer as own user
2. Open printed URL
3. Check service status/state location

### Pass criteria

- Console reachable loopback
- Next enrollment step printed

### Fail criteria

- Hunt docs for URL/code/status

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
