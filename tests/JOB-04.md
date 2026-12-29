---
type: "Soulsteads Test Case"
title: "JOB-04: Release readiness board"
description: "Executable Soulsteads test case JOB-04."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-04"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 56
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Skillstore", "Forge", "Gateway"]
x-soulsteads-role: "Release owner, checklist worker and approval operator"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-04: Release readiness board

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-03](JOB-03.md)

**User job:** Prepare release with checklist, workflow, approvals, blockers.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Skillstore, Forge, Gateway

**Role:** Release owner, checklist worker and approval operator

**Severity:** P0

### Preconditions / fixtures

- Dedicated private Forge database, reviewed checklist, Workboard release-preparation issue and local Gateway mock-read fixture for a harmless sample product; operator identity and expected go/no-go criteria agreed before run. No tag, upload or release.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create release issue/board.
2. Assign reviewed checklist skill.
3. Run/schedule Forge readiness.
4. Approve sensitive Gateway checks.
5. Record go/no-go decision.

### Expected results

1. The release issue appears on the intended board and identifies its scope and acceptance criteria.
2. The reviewed checklist version associated with the release is visible and matches the approved digest or version.
3. The Forge run or scheduled trigger is traceable to that checklist and release issue with its execution ID.
4. Consent is recorded for the exact sensitive fixture checks, and Gateway receipts link each approved action to the corresponding run.
5. The recorded go/no-go decision aligns with the visible checklist outcomes, blockers and approvals across the products.

### Negative / recovery cases

- Produce a known missing artifact fixture and one declined synthetic pending check; record that readiness remains incomplete with blocker visible. Restore artifact, rerun documented checks, record decision separately from original failure.

### Pass criteria

- Checklist, run, blockers, approvals, decision agree across products.

### Fail criteria

- Team manually reconciles Forge/Workboard/Gateway state.

### Blocked criteria

- Block missing database, runtime, approval interface, verified reviewed skill, or supported Workboard/Forge link; do not equate simulated decision with native release readiness.

### Evidence

- Builds, checklist version, issue/run IDs, mock request decision/receipt, missing/returned artifact digest, actual local result and explicit go/no-go rationale.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop schedule and mock fixture services, retain issue/report and remove test database only after evidence capture.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
