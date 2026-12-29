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
| Verify the released SDK before registry publication | [Release evidence](../tests/CHAT-PACKAGE-02.md) | Tagged source, four native targets, seven checksums, published assets and skipped upload jobs |
| Ship the reviewed upstream notices for Apple dependencies | [Native packages](../tests/NATIVE-NOTICES-01.md) | Product-specific lock and origin checks, exact license bytes, Linux comparisons and both native Apple archives |
| Stage the correct private service on each platform | [Router service](../tests/ROUTER-SERVICE-01.md) | Native launchd and systemd checks, long temporary paths, deliberate socket path rejection and unchanged user services |
| Check chat settings before startup | [Messaging configuration](../tests/MSG-CONFIG-01.md) | All six provider blocks, private diagnostic markers, corrected input and zero provider traffic in both feature sets |
| Connect a reviewed keyless private model | [Private model setup](../tests/MSG-PRIVATE-01.md) | Approved address class, no-key peer observation and profile isolation |
| Control the intended native chat session | [Scoped native actions](../tests/CHAT-MENU-05.md) | Actor, session and one-use outcomes with independent counters |
| Target the exact Slack or Mattermost thread | [Slack links and shortcuts](../tests/CHAT-SLACK-01.md), [Mattermost legacy and aliases](../tests/CHAT-MM-01.md) | Verified installation or private proxy, thread root, requester and independent counts |
| Configure provider menus after owner enrollment | [Discord bindings](../tests/MSG-DISCORD-01.md), [Slack native models](../tests/MSG-SLACK-01.md) | Ordinary settings, denied legacy save, durable binding and distinct browser, provider and model evidence |
| Inspect work by project | [Harness inventory](../tests/HARN-WORK-01.md), [suite inventory](../tests/SUITE-WORK-01.md) | Exact project, bounded and redacted output, stale evidence, saved state and unchanged provider counts |
| Review mixed changes and their inverse | [File creation and replacement](../tests/HARN-EDIT-01.md) | Exact review, identity and absence checks, partial outcome and independent undo and redo |
| Clarify a task before reviewing a file effect | [ACP form negotiation](../tests/HARN-ACP-QUEST-01.md), [Workspace questions](../tests/MSG-QUEST-01.md) | Answer and decline, retired controls, exact attempt binding and distinct file approval |
| Verify the selected Harness route | [Offline readiness](../tests/HARN-DOCTOR-01.md), [live probes](../tests/HARN-DOCTOR-02.md) | Redaction, zero offline effects, feature-specific observations and exact model IDs |
| Reuse and observe a named child | [Role grants](../tests/HARN-ROLE-01.md), [child activity](../tests/HARN-ROLE-02.md) | Tool subset, parent-scoped budget and historical identity, bounded activity and exact live correction |
| Remove and recover editor work | [ACP archive and restore](../tests/HARN-ACP-REMOVE-01.md) | Advertised removal, exact owned idle scope, same history after restore and refusal during held work |
| Clarify a task in full-screen chat | [Route variants](../tests/HARN-TTY-QUEST-01.md), [terminal controls](../tests/HARN-TTY-QUEST-02.md) | Numbered answer, independent file review, stale input, decline and cancellation |
| Return to detached suite work | [Detached review, correction and recovery](../tests/SUITE-BG-01.md) | Same task after launcher exit, independent decision counts, correction delivery and engine-scoped recovery |

## Pass criteria

- Reference is complete, current with named tests, and links resolve.
- Every entry maps to a test, product, journey, risk, fixture, or pattern with pass/fail criteria.

## Fail criteria

- Entry is orphaned, stale, duplicated, or points to missing criteria.
- Reference claims coverage that no named test proves.
