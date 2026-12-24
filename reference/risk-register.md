---
type: "Test Reference"
title: "Risk register"
description: "Soulsteads test plan concept: Risk register."
tags: ["soulsteads", "test-plan", "reference"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "reference/risk-register.md"
---

# Risk register

| Risk | Severity | Test IDs | Mitigation |
|---|---|---|---|
| Broad credential inheritance | P0 | SEC-02, GATE-01, JOB-06 | Gateway scoped operations |
| False health confidence | P0 | MGR-03, REL-01 | Plain health states with fix |
| Release/docs drift | P0 | JOURNEY-05, UI-03 | Release truth gate |
| Approval ambiguity | P0 | GATE-02, SEC-03 | Exact distinguishable approvals |
| Agent onboarding friction | P1 | BOARD-01, JOB-02 | Guided registration/key issuance |
| Evidence trap | P1 | BOARD-04 | Inline validation |
| Identity fragmentation | P1 | ID-01, ID-02, JOB-14 | Unified identity model/labels |
| Computer prerequisite surprise | P1 | COMP-01, JOB-12 | Doctor next steps |

## Pass criteria

- Reference is complete, current with named tests, and links resolve.
- Every entry maps to a test, product, journey, risk, fixture, or pattern with pass/fail criteria.

## Fail criteria

- Entry is orphaned, stale, duplicated, or points to missing criteria.
- Reference claims coverage that no named test proves.
