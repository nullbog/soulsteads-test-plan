---
type: "Soulsteads Test Case"
title: "MGR-UI-23: Theme contrast motion"
description: "Executable Soulsteads test case MGR-UI-23."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-23"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 147
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Keyboard user testing supported themes and accessibility settings"
x-soulsteads-severity: "P2"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-23: Theme contrast motion

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Use in dark/light/forced colors

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Keyboard user testing supported themes and accessibility settings

**Severity:** P2

### Preconditions / fixtures

- Actual running console, supported theme(s), OS reduced-motion/forced-colors modes and known state chips.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Capture default theme Overview and detail with health chips; inspect text contrast and focus.
2. Switch supported theme or OS preference, compare same fixture state; record unsupported theme honestly.
3. Check enabled/disabled buttons, input errors, chart/status legend and color-independent text.
4. Enable reduced motion and forced-colors/high-contrast if supported, repeat keyboard and dialog action.
5. Zoom browser to 200%, verify content/main action reflows and status remains readable.


### Expected results

1. The default Overview and detail show readable text, health labels and focus indicators.
2. Supported theme or OS changes preserve the same fixture state; unsupported options are recorded.
3. Enabled, disabled, error and status states have readable text or legends in addition to color.
4. Supported reduced-motion and high-contrast modes retain keyboard and dialog operation.
5. At 200% zoom the content reflows and the main action and status remain readable.

### Negative / recovery cases

- With supported high-contrast or reduced-motion settings, a disabled action remains distinguishable and cannot be activated.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Text, focus and status readable in supported modes; no color-only meaning.
- Reduced-motion/forced-color and zoom do not hide required operations.
- Actual screenshots compared against same fixture/build, not mockups.

### Fail criteria

- Focus disappears, disabled state indistinguishable, contradictory colors, unreadable labels, action lost on zoom.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Same-screen captures by theme/mode, contrast and focus observations, zoom action.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
