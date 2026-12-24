---
type: "Soulsteads Test Case"
title: "ROUTER-01: Alias capability failure"
description: "Executable Soulsteads test case ROUTER-01."
tags: ["soulsteads", "test-case", "03-talk-to-an-agent", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ROUTER-01"
x-soulsteads-source: "journeys/03-talk-to-an-agent.md"
x-soulsteads-phase: "03-talk-to-an-agent"
x-soulsteads-order: 14
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ROUTER-01: Alias capability failure

Source: [journeys/03-talk-to-an-agent.md](../journeys/03-talk-to-an-agent.md)

Depends on: [HARNESS-01](HARNESS-01.md)

**User job:** Route Harness through model alias.

### Steps

1. Create text-only alias/route.
2. Send direct chat completion.
3. Run Harness tool-calling request.
4. Read error/log/dashboard.
5. Add tools capability and retry.

### Pass criteria

- Direct request succeeds.
- Tool failure names alias/route and missing tools capability.
- Retry succeeds after capability fix.

### Fail criteria

- Empty/generic provider error.
- Dashboard hides alias capabilities.
- Read-only label contradicts draft/apply behavior.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
