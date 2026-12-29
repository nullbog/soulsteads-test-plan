---
type: "Soulsteads Test Case"
title: "PRODUCT-WORKBOARD-BOARD-01: Create team workspace"
description: "Executable Soulsteads test case PRODUCT-WORKBOARD-BOARD-01."
tags: ["soulsteads", "test-case", "workboard", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WORKBOARD-BOARD-01"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 210
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Workboard"]
x-soulsteads-role: "Team project owner registering worker and reviewer identities"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WORKBOARD-BOARD-01: Create team workspace

Source: [products/workboard.md](../products/workboard.md)

**Related journey:** [BOARD-01](../tests/BOARD-01.md) (same user capability, independently scoped product check).

**User job:** Set up shared work.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard

**Role:** Team project owner registering worker and reviewer identities

**Severity:** P0

### Preconditions / fixtures

- Fresh actual Workboard isolated board, owner setup mode documented for exact build, TEAM project, Launch sprint and separate fixture worker/reviewer accounts. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Sign in as owner.
2. Create TEAM project.
3. Create Launch sprint.
4. Register worker/reviewer agents.
5. Issue separate keys.

### Expected results

1. The signed-in owner can open the project management actions for the fixture workspace.
2. The new TEAM project appears in the project selector and becomes the selected project with visible creation feedback.
3. The Launch sprint belongs to TEAM, appears in its sprint controls, and is selected or linked after creation.
4. The worker and reviewer appear as distinct registered agents with their assigned roles visible.
5. Separate keys are issued for the two fixture agents with documented scope and custody guidance, including the warning against sharing an owner key.

### Negative / recovery cases

- Cancel one registration or key issuance preview and confirm no record created; if unsupported UI registration use documented local operator handoff and label it. No owner key reuse.

### Pass criteria

- Project/sprint creation auto-selects and confirms.
- Agent registration/key issuance is UI-guided or clearly linked.
- Owner key sharing warning visible.

### Fail criteria

- Roster visible but registration/key issuance requires CLI discovery.
- Local-operator mode must be guessed.

### Blocked criteria

- Required actual Workboard service, supported enrollment or isolated actor roles unavailable; note source vs release gaps.

### Evidence

- Blank setup and project/sprint/roster screens, exact IDs, role-labeled redacted credential receipts and next action.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove only test board and identities after evidence, or retain fixture for BOARD-03.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
