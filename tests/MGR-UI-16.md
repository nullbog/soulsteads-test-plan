---
type: "Soulsteads Test Case"
title: "MGR-UI-16: Setup tasks"
description: "Executable Soulsteads test case MGR-UI-16."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-16"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 140
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner of a disposable setup target"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-16: Setup tasks

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Generate valid setup

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Owner of a disposable setup target

**Severity:** P0

### Preconditions / fixtures

- Fresh local fixture and supported profile/application kinds; one invalid harmless port/path value.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open Setup and choose a specific user job, machine and supported component. Inspect defaults and labels.
2. Enter invalid test path/port or unsupported kind only through ordinary form; verify clear field error and no applied config.
3. Correct details and inspect generated preview/diff; validate using documented operation. Cancel once and compare prior inventory.
4. Approve validated fixture-only change, then reload records and verify exact new enrollment matches preview.
5. Open target app/service and check actual first operation independently; distinguish policy accepted from running.


### Expected results

1. Setup identifies the chosen job, machine, component and actual defaults.
2. The invalid path, port or kind receives a field-level explanation with no applied configuration.
3. The corrected preview validates and its diff matches the intended change; cancel preserves inventory.
4. The approved fixture enrollment matches the preview after reload.
5. A native operation separately establishes whether the target actually runs.

### Negative / recovery cases

- Enter an invalid fixture path or port; the field error appears and no configuration is applied.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Form offers supported kinds, exact target, normalized URL and actionable field errors.
- Generated policy accepted; preview/cancel/apply and validation explicit.
- Resulting resource matches intended fixture, actual service/app result separate.

### Fail criteria

- Invalid policy generated, hidden apply, incorrect defaults/target, cancel changes state, or accepted policy called usable app.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Setup options, invalid form, diff/validation/cancel/apply receipts, resultant resource.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
