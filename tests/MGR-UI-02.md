---
type: "Soulsteads Test Case"
title: "MGR-UI-02: Navigation and attention badges"
description: "Executable Soulsteads test case MGR-UI-02."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-02"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 126
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Signed-in fixture operator"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-02: Navigation and attention badges

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Find next action

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Signed-in fixture operator

**Severity:** P0

### Preconditions / fixtures

- Local-only console and seeded three-resource fleet with one known finding and fixture task requiring attention.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Overview from fresh sign-in, identify primary navigation, current scope and first actionable finding.
2. Seed one supported stale resource or test failure, refresh and compare badges with actual native source status.
3. Open attention item through navigation, follow exact resource and reason; resolve only the disposable finding using documented action.
4. Return to Overview, verify associated status/badge update and no disappearance of an unresolved item.
5. Repeat phone menu and keyboard navigation; record clicks/time to find item and return.


### Expected results

1. Overview identifies navigation, current scope and any actionable finding.
2. The seeded failure and badge agree with the native source after refresh.
3. The attention link opens the exact resource and reason, and the approved fixture resolution succeeds.
4. The resolved badge updates while a separate unresolved item remains visible.
5. The phone menu and keyboard reach the item and return; clicks and time are recorded.

### Negative / recovery cases

- Leave one finding unresolved while repairing another; the remaining source item and its badge do not disappear falsely.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Next action visible without reading raw config, badge count matches observed supported items.
- Manager-only vs linked native-product attention is labeled; item destination and owner clear.
- Mobile menu and keyboard can reach item, resolution updates without stale badge.

### Fail criteria

- Badge claims universal queue unsupported, item hidden or points to wrong resource, nav leaves user without next action.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Overview before/after, item detail and linked native state, click count, mobile menu.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
