---
type: "Test Journey"
title: "Detailed UI state matrix"
description: "Soulsteads test plan concept: Detailed UI state matrix."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:10:00Z"
x-soulsteads-path: "journeys/27-detailed-ui-state-matrix.md"
---

# Detailed UI state matrix

## UI-DETAIL-01: Empty loading error success states

**User job:** Understand every screen

**Role / build:** Fixture owner/authorized role using actual running product, not mock; compare exact release/source and recorded viewport. Human approval for any real external account or consequential test operation.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Manager, Workboard, Skillstore and applicable native UIs

**Role:** Signed-in owner of a disposable record

**Severity:** P0

### Preconditions / fixtures

- Seven actual dashboards, both empty and seeded fixture records, supported test service pause/restore.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open actual product with empty state; record first action and explanation per screen.
2. Create one harmless fixture record via supported UI/owner route and confirm populated state.
3. Use filter with no match and clear it; confirm known record still exists.
4. Observe legitimate loading from a slow test fixture and stop/disconnect test service; capture unavailable/stale/error and last observed time.
5. Restore service or retry and confirm exact prior record, correct status and first action.


### Expected results

1. The empty screen explains its state and identifies its first action.
2. The supported fixture creation produces a visible populated record.
3. The no-match state is identified as filtered and clearing it restores the record.
4. Loading is distinct from empty; disconnection shows an error or stale state with last observation.
5. Recovery shows the same prior record, current status and appropriate action.

### Negative / recovery cases

- Disconnect the fixture after a populated observation; stale/error is distinct from an empty list and recovery restores the same record.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Empty, filter-empty, loading, stale/error and populated distinct and actionable.
- No placeholder is presented as actual data; last observation timestamp and retry visible.
- Restored state matches fixture and no secret captured.

### Fail criteria

- Blank/dead-end screen, stale green, zero count during load, record lost, or no recovery path.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Per app state matrix with live screenshots and fixture state, timestamps, recovery.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-DETAIL-02: Long content and dense data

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

## UI-DETAIL-03: Forms validation and recovery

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

## UI-DETAIL-04: Attention queue consistency

**User job:** See what needs humans

**Role / build:** Fixture owner/authorized role using actual running product, not mock; compare exact release/source and recorded viewport. Human approval for any real external account or consequential test operation.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Manager, Workboard, Gateway, Forge

**Role:** Operator and authorized native fixture owner

**Severity:** P0

### Preconditions / fixtures

- Benign local pending review, failed run and stale machine fixture; no real external actions.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Create each test item through normal supported workflow and capture owning app state/ID.
2. Open Manager or product-specific attention UI and record what it truly aggregates vs links/manual handoffs.
3. Find exact target, owner, age, reason and next action; follow native link and verify same item.
4. Resolve the harmless fixture through approved local action; confirm actual source status then refreshed attention.
5. Leave another fixture unresolved and compare counts/stale state; repeat from mobile.


### Expected results

1. Each fixture item has a source app, ID and initial state.
2. The attention view distinguishes actual aggregation from native links or manual handoffs.
3. The target, owner, age, reason and next action agree with the linked native item.
4. The approved resolution changes the source first and is reflected after attention refresh.
5. The unresolved control remains visible with consistent count/staleness, including on mobile.

### Negative / recovery cases

- Resolve one harmless item while leaving another unresolved; source state and any supported attention count retain the remaining ID.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Each advertised queue item matches source record; scope and freshness clear.
- User can reach precise next action and known outcome from mobile; resolution status updates only after source truth.
- Unsupported aggregation or disconnected app labeled rather than invented unified queue.

### Fail criteria

- Hidden/stale item, wrong destination/identity, dismissal mistaken for resolution, or native failure presented as all clear.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Item IDs, owning screens, attention before/after and unresolved control item.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-DETAIL-05: Navigation and deep links

**User job:** Share exact state

**Role / build:** Fixture owner/authorized role using actual running product, not mock; compare exact release/source and recorded viewport. Human approval for any real external account or consequential test operation.

**Human gate:** true (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Manager, Workboard and applicable native UIs

**Role:** Authorized owner and separate read-only fixture user

**Severity:** P1

### Preconditions / fixtures

- Actual seeded issue/run/skill/app resource, distinct test owner and supported read-only role; no secrets in URL.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open known object through app list; capture documented deep link and identity.
2. Open link in new authorized tab, confirm same item and expected login-or-landing state.
3. Sign out then revisit via normal navigation; sign in as same authorized user and confirm item lands appropriately.
4. Open ordinary supported separate read-only identity; verify allowed view and actions correctly labeled.
5. Delete/archive only benign fixture via explicit owner approval or use nonexistent fixture ID supported by UI; verify not-found/recovery and back navigation.


### Expected results

1. The list opens the known object and its documented link identifies it.
2. A new authorized tab reaches the same object or its expected login gate.
3. After sign-out and same-user sign-in, navigation returns to the intended object.
4. The read-only identity sees only its permitted view and clearly labeled actions.
5. The absent or approved archived fixture shows a recoverable not-found state and back navigation works.

### Negative / recovery cases

- Open a nonexistent fixture ID and use back navigation; the UI reports not-found without exposing another object.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Deep link points at exact object, app identity and authorization boundary clear.
- Signed-out/role-dependent views behave as documented; no secret-bearing URL.
- Missing object has meaningful recovery; normal back/navigation maintains scope.

### Fail criteria

- Wrong object or origin, private content after sign-out, unauthorized role mislabeled or dead-end missing item.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Object ID, redacted URL, authorized and role-specific view, not-found and recovery.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-DETAIL-06: Visual regression and theme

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
