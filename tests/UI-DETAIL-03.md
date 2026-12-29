---
type: "Soulsteads Test Case"
title: "UI-DETAIL-03: Forms validation and recovery"
description: "Executable Soulsteads test case UI-DETAIL-03."
tags: ["soulsteads", "test-case", "27-detailed-ui-state-matrix", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "UI-DETAIL-03"
x-soulsteads-source: "journeys/27-detailed-ui-state-matrix.md"
x-soulsteads-phase: "27-detailed-ui-state-matrix"
x-soulsteads-order: 174
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard and applicable native UIs"]
x-soulsteads-role: "Authorized fixture editor using keyboard"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-DETAIL-03: Forms validation and recovery

Source: [journeys/27-detailed-ui-state-matrix.md](../journeys/27-detailed-ui-state-matrix.md)

**User job:** Fix mistakes

**Role / build:** Fixture owner/authorized role using actual running product, not mock; compare exact release/source and recorded viewport. Human approval for any real external account or consequential test operation.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Manager, Workboard and applicable native UIs

**Role:** Authorized fixture editor using keyboard

**Severity:** P1

### Preconditions / fixtures

- One ordinary editable form in each UI, harmless invalid/duplicate input and documented save/cancel path.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Enter valid partial text then leave required field blank; submit and inspect field error.
2. Correct field but use fixture duplicate/invalid supported value; confirm non-destructive feedback and retained draft.
3. Navigate back/reload per documented draft contract; check warning or retained input.
4. Cancel one edit and compare stored record; reopen and correct, save once.
5. Refresh and verify exact record and success toast, no duplicate; test compact viewport and keyboard.


### Expected results

1. A required-field error identifies the missing field while retaining valid partial input.
2. The duplicate or invalid value receives non-destructive feedback and the draft remains.
3. Back or reload behaves according to the documented draft/warning contract.
4. Cancel leaves the stored record unchanged; the corrected edit saves once.
5. Refresh shows the exact saved record and success feedback without duplication; keyboard and compact use remain possible.

### Negative / recovery cases

- Submit with a required field missing; field feedback appears, the partial draft stays intact and no record is created.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Errors name field and fix, preserve unrelated input, cancel leaves record intact.
- Success receipt and stored record match once; documented discard behavior clear.
- Forms usable in keyboard/mobile view.

### Fail criteria

- Opaque error, reset without warning, silent save failure, duplicate mutation or hidden submit.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Actual form screenshots before/error/corrected/save, exact stored record, keyboard/mobile result.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
