---
type: "Test Journey"
title: "UI experience"
description: "Soulsteads test plan concept: UI experience."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/19-ui-experience.md"
---

# UI experience

## UX-01: Attention queue

**User job:** See every decision/blocker in one place

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Workboard, Gateway, Forge

**Role:** Fixture operator and authorized native product owner

**Severity:** P0

### Preconditions / fixtures

- Local synthetic Workboard review, Gateway benign pending decision, Forge harmless failed run and stale Manager resource; actual products/roles.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create each fixture item through documented native path and note id/owner/status
2. Open advertised attention queue or Manager overview; distinguish native links vs actually aggregated data
3. Follow a selected item to exact source and inspect age, reason, owner, next action
4. Resolve an authorized harmless fixture item, refresh and compare native status with queue; leave one unresolved
5. Repeat compact/mobile and keyboard review; inspect count and clear filters


### Expected results

1. Each fixture has a recorded source ID, owner and initial status.
2. The queue or overview identifies which items are aggregated and which require a native link.
3. The link opens the same item with its available age, reason, owner and next action.
4. The resolved item reflects its source status after refresh; the unresolved item remains.
5. Counts and cleared filters match the fixture, and the queue is reachable by keyboard and at compact width.

### Negative / recovery cases

- Leave one synthetic decision unresolved while resolving another; the unresolved source ID and queue entry remain visible after refresh.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Queue names actionable targets and scope honestly
- Resolution based on source state, not dismissing banner; unresolved remains visible
- Mobile attention can be found and acted upon within supported scope

### Fail criteria

- Wrong count/identity, hidden unresolved item, stale green or invented global queue
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Source IDs, queue before/after, actual resolution and remaining control item, mobile captures.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UX-02: Identity and boundary banner

**User job:** Know who/what/where agent acts

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Messaging, Workboard, Model Router

**Role:** Test owner and a separate fixture role

**Severity:** P1

### Preconditions / fixtures

- Actual product dashboards and Messaging with distinct authorized test owner/observer/backend and known project/workspace.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Sign in as test owner and identify human/account role, current app and project on first usable screen
2. Open actual object/session detail and identify agent/backend/model/workspace labels if relevant
3. Switch to independent fixture role/backend through supported flow and compare identity/status before/after
4. Sign out and reopen native app from Manager; confirm correct login/role rather than assumed inherited identity
5. Refresh and inspect error/unsupported action label; compare all identity observations with actual fixture config


### Expected results

1. The first usable screen identifies the signed-in account, role, app and applicable project.
2. Relevant agent, backend, model and workspace labels match the open object or session.
3. The supported switch changes the displayed identity or status to the selected fixture.
4. The native app shows its own appropriate sign-in or role after Manager handoff.
5. Identity and unsupported-action labels agree with fixture configuration after refresh; unknown values are explicit.

### Negative / recovery cases

- Switch to a different fixture role or backend and verify the identity changes visibly; sign-out must not retain the previous private view.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Visible identity, role, project/session and permission boundary accurate where applicable
- Role/backend changes and native sign-in boundaries explicit
- Unavailable/unknown identity labeled, no silent fallback

### Fail criteria

- Ambiguous local agent, wrong role/model, private record unexpectedly visible or source-only identity claim
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Role-labeled captures and fixture identity/backend/session IDs, sign-in/out and switch evidence.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UX-03: Next-action empty states

**User job:** Start from empty without docs

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Workboard, Skillstore

**Role:** Signed-in fixture owner

**Severity:** P2

### Preconditions / fixtures

- Actual fresh empty state for each web product, plus seeded and filtered-no-match fixture; supported build paths documented.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open blank signed-in home and identify one primary first useful action without scroll/source knowledge
2. Follow CTA and inspect required fields/prerequisites, cancel once and verify no state change
3. Complete one supported harmless action; capture populated view and evidence
4. Filter to no-match and clear; compare empty copy with true new setup
5. Stop/reconnect fixture service and verify unavailable copy differs from empty; repeat mobile


### Expected results

1. The blank home explains its empty state and presents a reachable first action.
2. The CTA opens the intended flow with prerequisites; cancel leaves state unchanged.
3. The completed fixture action appears in the populated view.
4. A no-match filter is identified as filtered; clearing it restores the record and differs from new setup.
5. Disconnect and recovery produce unavailable and restored states distinct from empty, including on mobile.

### Negative / recovery cases

- Filter out a known record and then clear the filter; the no-match message is distinct from a new installation and the record returns.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Empty state names why empty, first action and honest prerequisites
- CTA reaches correct flow, cancel no-op, populated state observable
- Filtered/loading/unavailable states distinct and primary action reachable

### Fail criteria

- Dead-end inventory, generic empty UI masks failure, wrong CTA or silent mutation
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-app empty/CTA/populated/filtered/offline screenshots and actual fixture record.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UX-04: Error copy with owner and fix

**User job:** Recover from failure

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Workboard, Gateway, Forge

**Role:** Fixture operator authorized to repair a local prerequisite

**Severity:** P1

### Preconditions / fixtures

- Disposable wrong credential, invalid config input, stopped local service, missing documented dependency and harmless invalid path fixtures.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Trigger each ordinary user-visible failure on exact supported build with safe test state
2. Record literal message, affected object, owner, and proposed recovery; distinguish unavailable from unauthorized
3. Follow documented repair for invalid input or missing prerequisite without loosening protection
4. Retry only safe fixture operation and verify actual result, preserving previous state
5. Revisit UI status and confirm message cleared or blocker retained; test compact viewport


### Expected results

1. Each triggered failure produces a user-visible message for the selected fixture.
2. The record captures the literal message, affected object, responsible owner and recovery, without exposing secrets.
3. The documented repair corrects the selected input or prerequisite without reducing protection.
4. The safe retry reports its actual outcome and preserves unrelated prior state.
5. The repaired message clears or an unresolved blocker remains explicit, including at compact width.

### Negative / recovery cases

- Enter a known invalid fixture value, correct only that value and retry; the error clears only after the actual operation succeeds.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Message says what failed, affected identity, recoverable next action and what stayed intact
- Valid repair produces real next result without unsafe steps
- Unresolved cases remain explicit and product-specific; no raw secrets

### Fail criteria

- Unexplained empty 502, opaque generic error, impossible fix, leaked credential or misleading green
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact redacted error and screenshot, fixture reason, before/after retry and outcome.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UX-05: Consistent console shell

**User job:** Transfer learning across products

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Workboard, Skillstore, Forge, Gateway, Model Router

**Role:** Signed-in fixture operator using keyboard and compact viewport

**Severity:** P2

### Preconditions / fixtures

- Actual Manager, Messaging, Workboard, Router, Skillstore, Forge and Gateway dashboards with appropriate fixture accounts.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open signed-out/auth form in each and compare local proof guidance, invalid input and sign-out behavior
2. Open equivalent empty, loading and populated view; check headings, primary action, state label and timestamps
3. Complete a comparable harmless form or review dialog with keyboard in two products; cancel once and verify no mutation
4. Inspect navigation/filters and app-specific identity, compare supported theme/viewport behavior
5. Record inconsistencies as concrete usability defects with exact build/screens, without requiring identical implementation


### Expected results

1. Each product exposes its actual sign-in proof, invalid-input feedback and sign-out behavior.
2. Equivalent views show identifiable headings, actions, state and timestamps, with differences recorded.
3. Keyboard use reaches the controls; cancel leaves the selected fixture unchanged.
4. Navigation, filters, identities and supported theme/viewport behavior can be compared per product.
5. Each reported inconsistency identifies a build and screen and is backed by a real action.

### Negative / recovery cases

- Cancel a harmless form in two supported products; neither source record changes and focus returns to an appropriate control.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Common vocabulary and interaction patterns predictable, product differences explicitly explained
- Dialogs/forms and sign-out give visible feedback, correct focus and owner/role
- Real functional action corroborates actual screenshots

### Fail criteria

- Different meaning for same status/key, unexplained auth route, hidden actions or unsupported uniform behavior claim
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Side-by-side actual screens, two completed harmless actions, cancel and focus evidence.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
