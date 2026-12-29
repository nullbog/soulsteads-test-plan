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

## Integration checks

| Desired job | Verification | Distinguishing evidence |
| --- | --- | --- |
| Choose conversations using credentials or links | [Directory and multi-select](../tests/CHAT-SCOPE-05.md), [room links](../tests/CHAT-SCOPE-01.md), [mention policy](../tests/CHAT-SCOPE-03.md) | Canonical saved IDs, audience controls, lookup and delivery counts |
| Control a coding client inside a chat app | [Native interactions](../tests/CHAT-MENU-01.md), [six apps and six backends](../tests/CHAT-MENU-02.md) | Capability response, actual client or simulation, source and destination identities, live readback |
| Read usage and compact the attached chat session | [Session commands](../tests/CHAT-MENU-04.md) | Attached capability, independent usage and summary counts, checkpoint and restart evidence |
| Review and authorize one action from chat | [All six decision surfaces](../tests/CHAT-MENU-03.md), [native file outcome](../tests/MSG-NATIVE-04.md) | Distinct requester and reviewer, receipt scope, denied and allowed tool counts, exact workspace bytes |
| Continue configuring an existing installation | [Regular settings](../tests/MSG-SETTINGS-01.md), [add native Harness](../tests/MSG-SETTINGS-02.md), [sign-in changes](../tests/MSG-SETTINGS-03.md) | Retained history, approved directory and session transitions |
| Confirm end-to-end delivery | [Real provider checks](../tests/CHAT-SCOPE-04.md), [real model behind a simulated transport](../tests/MSG-NATIVE-03.md) | Record provider authorization separately from model inference evidence |
| Qualify the distributable SDK and actual consumer | [Connector package and Messaging](../tests/CHAT-PACKAGE-01.md) | Exact archive digest, locked consumer and dry-run evidence |
| Connect a reviewed keyless private model | [Private model setup](../tests/MSG-PRIVATE-01.md) | Approved address class, no-key peer observation and profile isolation |
| Control the intended native chat session | [Scoped native actions](../tests/CHAT-MENU-05.md) | Actor, session and one-use outcomes with independent counters |

## Pass criteria

- Reference is complete, current with named tests, and links resolve.
- Every entry maps to a test, product, journey, risk, fixture, or pattern with pass/fail criteria.

## Fail criteria

- Entry is orphaned, stale, duplicated, or points to missing criteria.
- Reference claims coverage that no named test proves.
