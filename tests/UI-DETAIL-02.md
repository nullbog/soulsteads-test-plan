---
type: "Soulsteads Test Case"
title: "UI-DETAIL-02: Long content and dense data"
description: "Executable Soulsteads test case UI-DETAIL-02."
tags: ["soulsteads", "test-case", "27-detailed-ui-state-matrix", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "UI-DETAIL-02"
x-soulsteads-source: "journeys/27-detailed-ui-state-matrix.md"
x-soulsteads-phase: "27-detailed-ui-state-matrix"
x-soulsteads-order: 173
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard and applicable native UIs"]
x-soulsteads-role: "Observer of seeded long-content records"
x-soulsteads-severity: "P2"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-DETAIL-02: Long content and dense data

Source: [journeys/27-detailed-ui-state-matrix.md](../journeys/27-detailed-ui-state-matrix.md)

**User job:** Work at scale

**Role / build:** Fixture owner/authorized role using actual running product, not mock; compare exact release/source and recorded viewport. Human approval for any real external account or consequential test operation.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Manager, Workboard and applicable native UIs

**Role:** Observer of seeded long-content records

**Severity:** P2

### Preconditions / fixtures

- Representative 100 harmless records, long Unicode/Markdown paths and labels, small and big viewport.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Seed known record IDs using supported fixture method; capture initial count.
2. Search one distinctive long record and filter by role/state; verify count and ID.
3. Inspect detail, copy ID and read full content through supported control; check table pagination or scroll.
4. Resize desktop and compact/mobile, ensure same action and details accessible.
5. Clear query, return/reload and re-open same record; compare preserved state.


### Expected results

1. The seeded IDs and baseline count match the fixture.
2. Search and role/state filter return the intended long record and count.
3. The detail exposes full content and copyable ID; pagination or scrolling remains usable.
4. The same details and action remain reachable at desktop and compact sizes.
5. Clearing and reopening returns the same record and preserves documented state.

### Negative / recovery cases

- Search a nonexistent term and clear it; the known long record returns with the same ID and accessible action.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Long content readable without clipping actions; copyable stable IDs and useful search.
- Result counts correct, no-match distinct, no lost record on resize/reload.
- Primary action reachable under realistic density.

### Fail criteria

- Overflow hides action, truncated evidence unreadable, wrong filter result or record lost.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Seed size/IDs, search, no-match, detail, desktop/mobile screenshots.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
