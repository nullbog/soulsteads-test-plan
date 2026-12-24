---
type: "Test Journey"
title: "UI quality and consistency"
description: "Soulsteads test plan concept: UI quality and consistency."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/11-ui-quality-and-consistency.md"
---

# UI quality and consistency

These tests cover the UI-specific checks from the December 24, 2026 web UI review and live suite test: first-run guidance, terminology, screenshot/release truth, auth patterns, status language, empty/filter states, navigation overload, duplicate actions, loading/stale/disconnected states, dark/light consistency, and long-content behavior.

## A11Y-01: Keyboard primary actions

**User job:** Complete primary actions without a mouse.

### Steps

1. Complete Workboard approval, Gateway approval, Forge run, Skillstore review, and Manager setup using keyboard only.
2. Open and close every dialog with Escape.
3. After approval/closure, check where focus lands.

### Pass criteria

- Visible focus, logical order, Escape closes dialogs, focus returns.
- Focus moves to result heading after approval/closure.

### Fail criteria

- Focus lost to body after rerender.
- Duplicate button names without object context.
- Dialog traps focus or cannot be dismissed safely.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## A11Y-02: Screen reader and status

**User job:** Understand state without relying on color or layout.

### Steps

1. Navigate headings, landmarks, forms, tables, and dialogs by screen reader.
2. Submit invalid forms.
3. Complete async message, workflow run, and approval.

### Pass criteria

- Labels/errors are associated; live status updates once and clears stale text.
- Color is not the only status signal.
- Duplicate actions include object context.

### Fail criteria

- Waiting status remains after completion.
- Error is not announced or focused.
- Configure/Inspect/Save actions are indistinguishable.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-01: Empty, filtered-empty, loading, stale, disconnected states

**User job:** Tell whether there is no data, no match, still loading, stale data, or a broken connection.

### Steps

1. Open each console with empty state.
2. Apply filters that match nothing.
3. Throttle or stop the service during refresh.
4. Restore service and refresh.

### Pass criteria

- Empty state gives first action.
- Filtered-empty state names active filters and clear action.
- Loading, stale, disconnected, and recovered states are distinct.

### Fail criteria

- Empty catalog/board/queue looks broken.
- Filter-no-match looks like data loss.
- Stale data looks fresh.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-02: Navigation overload and progressive disclosure

**User job:** Find the next team action without scanning an operator console.

### Steps

1. Sign in to Manager, Forge, Gateway, Router, Skillstore, Workboard.
2. Count primary nav destinations.
3. Find approvals, first workflow, first skill review, first team tool, route health.
4. Check badges/counts for attention queues.

### Pass criteria

- Primary team actions are visible or badged.
- Advanced operator pages are labeled advanced.
- Nav order matches page/task order.

### Fail criteria

- Fourteen-destination nav with no badges or grouping.
- Approval/review queue hidden with no count.
- Configure/admin sections dominate first run.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-03: Screenshot, demo, and release truth

**User job:** Trust that screenshots/docs show the version being installed.

### Steps

1. Compare website/README screenshots with live release UI.
2. Compare release UI with `main` UI.
3. Check demo video placement and product card claims.

### Pass criteria

- Screenshots show current nav/labels or are labeled source/main.
- Demo appears where the adoption decision is made.
- Version/date/maturity visible beside claims.

### Fail criteria

- Screenshot omits newer nav or shows unreleased feature as current.
- Website undersells editable/team features.
- Demo buried in repo only.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-04: Terminology translation

**User job:** Understand operator language as a team action.

### Steps

1. Read first screen of each console.
2. List terms requiring explanation: resource, workload, route, alias, lease, claim, node policy, registry, runner, reconciliation, observation only.
3. Check whether UI gives plain-language next action beside term.

### Pass criteria

- Team outcome appears before operator internals.
- Raw JSON/config is behind details or advanced labels.

### Fail criteria

- User must know infrastructure vocabulary to start.
- Status terms contradict each other across pages.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-05: Long content, many rows, and density

**User job:** Scan real team data at scale.

### Steps

1. Create long issue titles, skill names, workflow IDs, route names, agent names.
2. Create many Workboard issues, Forge runs, Gateway approvals, Manager resources, Skillstore releases.
3. Test filters, search, pagination, board jump, table wrapping, mobile cards.

### Pass criteria

- Primary action remains visible.
- IDs can be copied; status chips do not wrap into confusion.
- Filters/search reduce work.

### Fail criteria

- Long content pushes action off-screen.
- Board/table overflow has no affordance.
- Raw IDs dominate human-readable result.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-06: Theme, contrast, motion, forced colors

**User job:** Use consoles in light/dark, reduced motion, and forced-colors modes.

### Steps

1. Toggle OS/browser dark mode where supported.
2. Enable reduced motion and forced colors.
3. Check focus rings, chips, disabled states, charts, status colors.

### Pass criteria

- Text/control contrast passes.
- Status remains understandable without color.
- Motion does not hide state changes.

### Fail criteria

- Dark/light inconsistency makes one console look broken.
- Focus or status disappears in forced colors.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-07: Time, timezone, and freshness

**User job:** Know whether state is current.

### Steps

1. Compare header, detail, schedule, board sync, run, approval expiry, audit times.
2. Change timezone or compare UTC/local labels.
3. Wait for live update and check relative age.

### Pass criteria

- Local time with timezone or relative age is primary.
- UTC is labeled when used.
- Expiry countdown matches server decision.

### Fail criteria

- Fresh data looks hours old.
- Header UTC conflicts with local detail without label.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
