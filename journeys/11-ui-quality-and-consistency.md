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

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual Workboard/Gateway/Forge/Skillstore/Manager test fixtures, browser keyboard only, approved harmless local decisions and forms.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Start sign-in and navigate primary sections using Tab/Shift-Tab, Enter and supported arrow keys; note visible focus and logical order
2. Open a fixture confirmation dialog via keyboard; inspect object-specific action names; cancel/Escape and check focus returns
3. Complete Workboard review, Forge run and Skillstore review with keyboard only, verifying actual result for each
4. For authorized benign Gateway mock decision and Manager setup preview, follow keyboard path; cancel unapproved action before effect
5. Observe focus after completed status/rerender and return navigation; record unreachable controls without mouse workaround
6. Repeat at compact viewport/browser zoom and verify actual task remains usable

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Visible logical focus and contextual button names enable supported primary action
- Dialogs maintain safe focus behavior and Escape/cancel no-op
- After completion focus lands meaningfully and real result matches expected fixture

### Fail criteria

- Focus lost to body/hidden, duplicate indistinguishable controls or no keyboard access
- Dialog trapped or mutation occurred on cancel
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Keyboard sequence, actual screenshots/focus and completed/canceled fixture IDs; browser/viewport.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## A11Y-02: Screen reader and status

**User job:** Understand state without relying on color or layout.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual supported UI and available real screen reader/assistive technology; separate browser accessibility tree as supplementary evidence, not equivalent.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Navigate real app landmarks/headings, forms and tables with screen reader; record meaningful order and object-specific names
2. Inspect role and status with color-independent labels, compare with visible fixture state
3. Submit harmless invalid field; verify precise error connected/announced, correct field and submit once
4. Send fixture message and run benign Forge workflow; verify async pending/complete status announced appropriately and no stale Waiting text
5. Review one mock approval through supported fixture flow and observe announcement/context, then cancel or approve only with explicit consent
6. Reopen result and sign out; verify accessible identity, status and focus remain truthful

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Labels/errors associated and meaningful; color not only status signal
- Async changes announced once as appropriate and stale status clears
- Equivalent real task outcome verified via assistive technology; missing lane blocked

### Fail criteria

- Unannounced errors/focus loss, repeated/stale live status
- Buttons indistinguishable without layout or screen-reader testing claimed using DOM alone
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Screen reader/browser/version, anonymized announcement notes and actual UI/result screenshots, blocked lanes.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-01: Empty, filtered-empty, loading, stale, disconnected states

**User job:** Tell whether there is no data, no match, still loading, stale data, or a broken connection.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

### Preconditions / fixtures

- Actual supported web UIs, isolated empty and seeded known-record fixture states, ordinary filters and a disposable dependency whose temporary unavailability is authorized. Record selected build and observation interval.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open each console with empty state.
2. Apply filters that match nothing.
3. Throttle or stop the service during refresh.
4. Restore service and refresh.

### Negative / recovery cases

- Compare empty dataset versus intentionally unmatched ordinary filter on known seeded data; use planned fixture unavailable state, not traffic or disruption against real services. Restore only the dedicated fixture and verify same known record and current freshness.

### Pass criteria

- Empty state gives first action.
- Filtered-empty state names active filters and clear action.
- Loading, stale, disconnected, and recovered states are distinct.

### Fail criteria

- Empty catalog/board/queue looks broken.
- Filter-no-match looks like data loss.
- Stale data looks fresh.

### Blocked criteria

- No supported UI, no seeded/empty fixture, missing status/refresh interval contract or consent to pause selected disposable dependency.

### Evidence

- Per-product screenshot matrix: true empty, filtered-empty, loading/stale/disconnected as supported, then recovered record plus active filter and last update time.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Clear ordinary filters, restore dedicated dependency if changed, sign out and retain original fixture records.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-02: Navigation overload and progressive disclosure

**User job:** Find the next team action without scanning an operator console.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

### Preconditions / fixtures

- Exact running web UIs for Manager, Forge, Gateway, Router, Skillstore and Workboard with known harmless team task and operator-approved role; empty and seeded states, desktop and narrower viewport if available.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Sign in to Manager, Forge, Gateway, Router, Skillstore, Workboard.
2. Count primary nav destinations.
3. Find approvals, first workflow, first skill review, first team tool, route health.
4. Check badges/counts for attention queues.

### Negative / recovery cases

- Use only visible navigation and ordinary accessibility controls. If action or queue is not supported for the selected product/role, label unsupported rather than assuming every product should have the same destinations. Test a no-pending-items view in addition to seeded queue and verify labels against actual records.

### Pass criteria

- Primary team actions are visible or badged.
- Advanced operator pages are labeled advanced.
- Nav order matches page/task order.

### Fail criteria

- Fourteen-destination nav with no badges or grouping.
- Approval/review queue hidden with no count.
- Configure/admin sections dominate first run.

### Blocked criteria

- No actual UI or supported task/role, missing fixture records for count checks, unsupported feature or viewport unavailable; report separately.

### Evidence

- Navigation inventory and click path from first screen, role/context, visible badges compared with actual benign fixture count, desktop/mobile viewport observations.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Leave fixture records unchanged, reset ordinary view filters and sign out; no configuration or approval modifications.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-03: Screenshot, demo, and release truth

**User job:** Trust that screenshots/docs show the version being installed.

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual public website/README screenshot or demo, exact released build and current source separately, identical fixture role and job.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. List media and associated product claims at adoption decision point, recording URL and stated version/date
2. Open actual release UI installed from verified package and capture same task/navigation state; compare screenshot controls and labels
3. Open actual exact source UI separately using same fixture goal and compare available features
4. Watch relevant demo and identify real job/steps and any mentioned setup; compare with actual supported first-use path
5. Classify each claim/media as release, source, preview, stale or unsupported and propose precise label or placement
6. Verify actual editable/read-only capability rather than relying on media alone

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Media/build scope transparent with version/date or clearly labeled historical example
- Decision point includes meaningful actual product proof
- Released vs source controls and actual task result agree with surrounding claim

### Fail criteria

- Unreleased feature shown as current release, editable UI described read-only incorrectly
- Mock or stale screenshot counted as current functionality or hidden manual setup
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Media URLs/captures, actual release/source screenshots, package digest/SHA and feature claim table.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-04: Terminology translation

**User job:** Understand operator language as a team action.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Unfamiliar tester plus actual supported console fixtures; operator terminology list from exact build, known user role/job.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Show first signed-in screen and ask tester to identify next action in their own words without source docs
2. Locate resource, workload, route, alias, lease, claim, node policy, registry, runner, reconciliation and observation labels where relevant
3. For each displayed term read nearby explanation and ask tester to connect it to a concrete task or boundary
4. Follow primary action through a harmless preview/first operation, record when raw config or developer jargon is encountered
5. Compare same status language across Manager/native apps; identify misleading synonyms or divergent meanings
6. Capture suggested plain-language clarification and actual navigation consequence

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Team outcome and next action visible before raw internal vocabulary
- Terms and status/permission boundaries explain concrete user impact
- Advanced config clearly labeled and user can complete supported first action

### Fail criteria

- Infrastructure vocabulary required to choose first step
- Same status means different state unexplained, raw keys dominate workflow
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Actual per-app screens, anonymized tester interpretation, action/time and terminology mapping.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-05: Long content, many rows, and density

**User job:** Scan real team data at scale.

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual seeded disposable app fixtures, 100+ harmless rows where supported, long Unicode titles/IDs/URLs and known target records.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record seed counts/IDs and baseline viewport; create long titles and names via documented fixture path
2. Open actual Workboard/Forge/Gateway/Manager/Skillstore lists and inspect first action and informative human labels
3. Search known long record, use supported filters/pagination/board navigation, verify counts and selected identity
4. Open record detail, read full text and copy nonsecret stable ID; verify truncated labels have accessible full result
5. Resize to compact mobile, examine intended internal scroll vs document overflow, reach primary action
6. Clear filters, refresh/back and compare original counts, record identity and status

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Known record discoverable by filter/search with accurate counts
- Long content preserves actions, status and readable details; copy ID available as appropriate
- Mobile and desktop retain observable record; no hidden data loss

### Fail criteria

- Long labels obscure action or status; no useful scroll affordance
- Incorrect filtered record, disappearing rows or raw IDs dominate job context
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Seed size/known IDs, list/detail/filter screenshots and real device or emulated viewport labels.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-06: Theme, contrast, motion, forced colors

**User job:** Use consoles in light/dark, reduced motion, and forced-colors modes.

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual fixture UI, supported theme(s), OS forced-colors/high contrast and reduced-motion, known status and dialog states.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Capture default Overview/detail with populated status labels, enabled/disabled controls and focus
2. Change supported theme/OS preference; compare same fixture state, note unsupported modes separately
3. Measure relevant text/control contrast using documented WCAG target or accessibility tooling; record actual samples rather than visual guess
4. Enable forced colors and reduced motion if supported; repeat keyboard focus, state labels and benign dialog action
5. At 200% zoom verify reflow, readable long content and access to dialog controls
6. Perform real supported fixture operation and compare status transition without relying on color/motion alone

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Readable text/control contrast with recorded measurement; visible focus
- Status meaning conveyed by text as well as colors; motion does not obscure state
- Supported settings preserve actual primary action at zoom and modes

### Fail criteria

- Focus/status disappears, unreadable labels or blocked action at zoom
- Unsupported mode claimed supported or static screenshot substituted for functional outcome
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Same-fixture capture by mode, contrast observations, focus and actual action proof.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UI-07: Time, timezone, and freshness

**User job:** Know whether state is current.

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual signed-in test dashboards, known fixture timestamps and synthetic near-term schedule/pending local decision; UTC/local zone recorded.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create harmless event at recorded UTC instant; compare board sync, Manager observation, Forge run and audit labels where supported
2. Change display/browser timezone between UTC and local; compare same exact object/event rather than new events
3. Trigger supported observation refresh and record timestamp and relative age from actual fixture source
4. For a benign test schedule/approval observe displayed due/expiry countdown versus actual documented server-side transition using fixture timing
5. Restore default zone and reload; compare event order, status and retained date/time labels
6. Record distinctions between stale observation, event time and current display time

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Time displayed with explicit timezone or understandable relative age
- Same event instant consistently represented across list/detail and zones
- Countdown/expiry matches observed actual fixture state; stale age distinct

### Fail criteria

- Fresh data looks hours old or header/detail conflict without label
- Displayed countdown implies success/pending contrary to actual server state
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Known UTC instants, timezone/browser, before/after captures and actual result/expiry observation.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
