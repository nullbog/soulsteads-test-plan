---
type: "Soulsteads Test Case"
title: "UI-DETAIL-06: Visual regression and theme"
description: "Executable Soulsteads test case UI-DETAIL-06."
tags: ["soulsteads", "test-case", "27-detailed-ui-state-matrix", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "UI-DETAIL-06"
x-soulsteads-source: "journeys/27-detailed-ui-state-matrix.md"
x-soulsteads-phase: "27-detailed-ui-state-matrix"
x-soulsteads-order: 177
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard and applicable native UIs"]
x-soulsteads-role: "Fixture operator using keyboard and supported accessibility settings"
x-soulsteads-severity: "P2"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-DETAIL-06: Visual regression and theme

Source: [journeys/27-detailed-ui-state-matrix.md](../journeys/27-detailed-ui-state-matrix.md)

**User job:** Keep UI coherent

**Role / build:** Fixture owner/authorized role using actual running product, not mock; compare exact release/source and recorded viewport. Human approval for any real external account or consequential test operation.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Manager, Workboard and applicable native UIs

**Role:** Fixture operator using keyboard and supported accessibility settings

**Severity:** P2

### Preconditions / fixtures

- Actual released/source UI captures with consistent fixture and exact build, desktop/mobile/theme lanes.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Capture known primary view and form/dialog on desktop, note viewport/DPR, browser, build and role.
2. Capture same fixture at compact widths and supported theme/OS preferences; compare primary controls and status labels.
3. Keyboard navigate a dialog/form and inspect focus, form labels, status announcements where available.
4. Zoom to 200%, reduce motion, and use long content seed; verify reflow, readability and known action.
5. Run actual primary operation, compare visual before/after and observed state, record new regressions without snapshot-only pass.


### Expected results

1. Captures record the actual build, role, browser, viewport and DPR for the same fixture.
2. Compact and supported theme captures retain reachable primary controls and readable status.
3. Keyboard focus, labels and available status announcements are identifiable.
4. At 200% zoom and reduced motion, long content reflows and the known action remains usable.
5. The actual operation produces the expected state change; visual regressions are recorded separately from functionality.

### Negative / recovery cases

- Cancel a dialog at 200% zoom with long content; no mutation occurs and focus remains visible or returns to the opener.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Primary task still completes; no clipping/action loss, visible focus and color-independent status.
- Real captures labeled version, role and viewport; actual device separate from emulation.
- Supported modes remain coherent; unsupported modes honest.

### Fail criteria

- Unreadable or inaccessible controls, visual screenshot only used as functional proof, old build shown as current, or theme hides status.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Same-fixture actual desktop/mobile screenshots, theme/zoom and keyboard observations, real task outcome.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
