---
type: "Soulsteads Test Case"
title: "GATE-02: Exact approval"
description: "Executable Soulsteads test case GATE-02."
tags: ["soulsteads", "test-case", "07-sensitive-external-action", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "GATE-02"
x-soulsteads-source: "journeys/07-sensitive-external-action.md"
x-soulsteads-phase: "07-sensitive-external-action"
x-soulsteads-order: 29
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["GATE-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# GATE-02: Exact approval

Source: [journeys/07-sensitive-external-action.md](../journeys/07-sensitive-external-action.md)

Depends on: [GATE-01](GATE-01.md)

**User job:** Approve one external action safely.

### Steps

1. Call approval-required route twice.
2. Open approval queue.
3. Distinguish two requests.
4. Inspect exact preview.
5. Cancel confirmation.
6. Approve once.
7. Resubmit exact request.
8. Resubmit altered request.

### Pass criteria

- Rows show short ID, created time, request ID, destination, expiry.
- Cancel says nothing approved.
- Queue/audit update or stale state is badged.
- Exact resubmit consumes approval; altered resubmit rejected.

### Fail criteria

- Identical approval rows.
- Native confirmation cancel silent.
- Manual refresh required with no stale indicator.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
