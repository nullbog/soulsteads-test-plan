---
type: "Test Reference"
title: "Traceability matrix"
description: "Soulsteads test plan concept: Traceability matrix."
tags: ["soulsteads", "test-plan", "reference"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "reference/traceability-matrix.md"
---

# Traceability matrix

| Desired job | Journey tests | Product tests | Known failures |
|---|---|---|---|
| Chat wedge | JOB-01, MSG-01 | Messaging, ACP, Harness | MSG-01, MSG-02 |
| Shared board | JOB-02, BOARD-01..05 | Workboard | BOARD-01, BOARD-03, BOARD-04 |
| PR reviewer | JOB-03, SEC-02, GATE-02 | Forge, Workboard, Computer, Skillstore, Gateway | GATE-02, COMP-01 |
| Release readiness | JOB-04, FORGE-01..03 | Forge, Workboard, Gateway | FORGE-01, JOURNEY-03 |
| Scoped action | JOB-06, GATE-01..03 | Gateway | GATE-02, GATE-03 |
| Skill governance | JOB-07, SKILL-01..02 | Skillstore, Home | SKILL-01, SKILL-02 |
| Operate suite | JOB-13, MGR-01..05 | Manager | MGR-02, MGR-03, MGR-04 |
| Admin lifecycle | JOB-14, JOB-15, ADMIN-01..04 | Entire suite | JOURNEY-05 |

## Pass criteria

- Reference is complete, current with named tests, and links resolve.
- Every entry maps to a test, product, journey, risk, fixture, or pattern with pass/fail criteria.

## Fail criteria

- Entry is orphaned, stale, duplicated, or points to missing criteria.
- Reference claims coverage that no named test proves.
