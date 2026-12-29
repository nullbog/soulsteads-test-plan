---
type: "Soulsteads Test Case"
title: "PRODUCT-WORKBOARD-BOARD-05: Board scale and mobile"
description: "Executable Soulsteads test case PRODUCT-WORKBOARD-BOARD-05."
tags: ["soulsteads", "test-case", "workboard", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WORKBOARD-BOARD-05"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 214
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-WORKBOARD-BOARD-04"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Workboard"]
x-soulsteads-role: "Project member inspecting a populated desktop or mobile board"
x-soulsteads-severity: "P2"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WORKBOARD-BOARD-05: Board scale and mobile

Source: [products/workboard.md](../products/workboard.md)

Depends on: [PRODUCT-WORKBOARD-BOARD-04](PRODUCT-WORKBOARD-BOARD-04.md)

**Related journey:** [BOARD-05](../tests/BOARD-05.md) (same user capability, independently scoped product check).

**User job:** Scan many issues and act from phone.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard

**Role:** Project member inspecting a populated desktop or mobile board

**Severity:** P2

### Preconditions / fixtures

- Actual Workboard fixture with at least 20 known harmless issues spanning supported statuses, known agent/sprint labels and long title; desktop and emulated 390x844 plus actual phone if authorized. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create issues in every status.
2. Filter by agent/type/sprint/open.
3. Jump to Done/In review.
4. Open issue detail on mobile.
5. Check last-synced time.

### Expected results

1. The dataset includes at least one distinguishable fixture issue in every documented status, in the intended column.
2. Agent, type, sprint and open-state filters return the expected records and counts for the prepared dataset.
3. The navigation control reaches Done and In Review and puts the correct lane and its cards in view.
4. Mobile detail opens the exact selected card, with readable content and the primary action in reach of normal scroll.
5. The last-synced label shows a local time with timezone or a relative age that identifies how fresh the board is.

### Negative / recovery cases

- Filter to no match then clear; confirm count and same known issue restored. Resize or fold, check issue action and observed last-sync state; no actual mobile claim from emulation.

### Pass criteria

- Jump control visible desktop/mobile.
- Scroll affordance clear; document does not overflow.
- Time is local with timezone or relative age.

### Fail criteria

- Columns cut off with no affordance.
- UTC time makes fresh data look stale.

### Blocked criteria

- Actual running board, supported fixture population, specific filter or physical device unavailable; classify each lane separately.

### Evidence

- Seed counts/IDs, status-column and jump captures, filters cleared/no match, detail on recorded viewport/device, sync timestamp.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove only seeded fixture if needed; preserve screenshots and count record.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
