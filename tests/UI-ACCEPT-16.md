---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-16: Computer real workspace and same-browser control"
description: "Executable Soulsteads test case UI-ACCEPT-16."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-16"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 230
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Computer", "optional Harness/Messaging"]
x-soulsteads-role: "Owner of isolated workspace and test agent."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-16: Computer real workspace and same-browser control

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** See what a working agent does and take control of the exact browser or desktop, then return it.

**Products:** Agent Computer, optional Harness/Messaging

**Role:** Owner of isolated workspace and test agent.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Supported Linux rootless container runtime, preapproved test image and actual browser/desktop capabilities; optional KVM separate and only if actual supported. No weakened browser/container isolation. Use local synthetic web page and harmless workspace report.

### Steps

1. Use documented CLI or web onboarding to create private workspace. Run harmless write of a report in workspace and verify path and expected content.
2. Start managed guest browser if supported, load local fixture page and record exact workspace/tab and visible marker. Open private viewer in authorized UI and confirm same page/session, not independently launched mock browser.
3. Watch agent activity; request takeover through documented viewer, verify explicit ownership state and agent pauses before human interaction.
4. Enter harmless fixture text in the same tab and return control explicitly. Verify agent resumes the exact tab/session and can read changed fixture state.
5. Close viewer during test takeover and verify documented safe state; reopen and hand back explicitly. Repeat desktop view if supported.
6. Stop/restart workspace through documented route, reopen report and compare digest; record browser/session continuity only if actually supported. Repeat over private remote route when authorized.


### Expected results

1. The private fixture workspace contains the harmless report at the expected path with expected contents.
2. The authorized viewer shows the actual managed guest browser’s recorded workspace, tab and local marker.
3. Takeover visibly transfers ownership and the agent pauses before human interaction.
4. The same tab contains the entered fixture text and the agent resumes only after explicit return of control.
5. Closing during takeover follows the documented safe state; reopening permits explicit handback where supported.
6. The report digest survives the documented restart; browser continuity and authorized remote results are recorded only when supported.

### Negative / recovery cases

- Missing engine, guest launch failure or unavailable KVM is blocked/fail per configuration, never desktop screenshot as browser proof; no disabling sandbox.
- A healthy workspace does not establish managed browser readiness. No public desktop/viewer links.

### Pass criteria

- Actual persistent report survives expected restart; real guest browser viewer matches same active tab and explicit control/return.
- Agent pauses while human holds ownership and no surprise handback; clear error if runtime missing.
- Desktop and browser separately qualified; physical device and private viewer results recorded.

### Fail criteria

- Mock/second tab mislabeled same session, guest browser fails yet marked pass, file lost, unexpected simultaneous control, insecure viewer workaround.

### Blocked criteria

- Missing supported engine/image/actual browser launch or optional KVM capability; no guest test substitution.

### Evidence

- Workspace ID, report digest before/after, real guest screen before/takeover/handback, observed marker, actual runtime/engine and browser logs.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Return control explicitly and stop/remove only disposable workspace when evidence is saved.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
