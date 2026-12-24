---
type: "Test Journey"
title: "Agent Manager web UI"
description: "Soulsteads test plan concept: Agent Manager web UI."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/23-manager-web-ui.md"
---

# Agent Manager web UI

## MGR-UI-01: Sign-in and enrollment UI

**User job:** Enter console safely

### Steps

1. Test owner enrollment, username/password, legacy access key, wrong credentials, expired code
2. Reload/new tab/sign-out

### Pass criteria

- Key/code help and recovery clear
- Session lifetime clear

### Fail criteria

- Vocabulary blur or wrong-key dead end

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-02: Navigation and attention badges

**User job:** Find next action

### Steps

1. Count nav destinations
2. Create findings/approvals/failures
3. Find attention from Overview/mobile

### Pass criteria

- Grouped nav with badges
- Primary action visible

### Fail criteria

- Fourteen destinations no priority

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-03: Overview empty and populated

**User job:** Understand fleet state

### Steps

1. Fresh local-only Overview
2. Populated suite Overview
3. Filter/search/clear

### Pass criteria

- First-team-tool CTA when empty
- Metrics/findings explain fix

### Fail criteria

- Filters dominate or false green

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-04: Agents logical grouping

**User job:** See agent dependencies

### Steps

1. Open worker/reviewer/team agents
2. Inspect resources across machines
3. Check shared gateway impact

### Pass criteria

- Logical agent vs native identity clear
- Dependencies grouped

### Fail criteria

- Path findings disappear or identity guessed

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-05: Machines reporting

**User job:** Know machine reachability

### Steps

1. Local/SSH/offline/stale machines
2. Refresh/repair
3. Add machine entry

### Pass criteria

- Reporting/stale/offline distinct
- Fix path clear

### Fail criteria

- Unavailable unexplained

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-06: Storage view

**User job:** Inspect storage safely

### Steps

1. Open Storage empty/populated
2. Filter/search
3. Follow finding

### Pass criteria

- Plain-language capacity/path state

### Fail criteria

- Raw paths without action

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-07: Containers view

**User job:** Observe/control enrolled containers

### Steps

1. Open Containers empty/enrolled
2. Inspect/control with permission
3. Deny unsafe action

### Pass criteria

- Control boundary explicit
- Confirmation exact

### Fail criteria

- Observation implied control

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-08: Services view

**User job:** Understand running vs enrolled services

### Steps

1. Foreground, systemd, missing, failed services
2. Restart enrolled service
3. Verify native app

### Pass criteria

- Reachable/unmanaged/enrolled distinct
- Restart consequence clear

### Fail criteria

- Zero counts imply nothing running

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-09: Applications handoff

**User job:** Open native apps confidently

### Steps

1. Open Workboard/Messaging/Forge/Gateway/Skillstore/Router
2. Expired native sign-in
3. Embedded/new-tab behavior

### Pass criteria

- Native sign-in warning
- Origin/loading/failure clear

### Fail criteria

- Green app masks path finding

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-10: Software catalog/install

**User job:** Install/configure/verify products

### Steps

1. Browse Software one/multiple machines
2. Check local install
3. Stage/install/configure/start/verify

### Pass criteria

- Catalog/staged/configured/running/verified distinct
- Default machine/prereq clear

### Fail criteria

- Disabled check unexplained or staged claimed ready

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-11: MCP Registry

**User job:** Enroll MCP servers

### Steps

1. Empty registry
2. Enroll Workboard/Forge/Skillstore MCP
3. Verify protocol vs port observation

### Pass criteria

- Enrollment next step
- Protocol verification labeled

### Fail criteria

- Port observation claimed MCP ready

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-12: Hermes view/discovery

**User job:** Enroll Hermes profiles

### Steps

1. Discover profiles
2. Add manually
3. Install/update guidance
4. Plugin view/disable where supported

### Pass criteria

- Discovery approval boundary clear
- Shared gateway impact visible

### Fail criteria

- Jargon empty state

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-13: OpenClaw view

**User job:** Enroll OpenClaw safely

### Steps

1. Empty/populated OpenClaw
2. Inspect profile/service
3. Follow fix

### Pass criteria

- Next action plain

### Fail criteria

- No entries dead end

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-14: Activity scope

**User job:** Audit Manager actions

### Steps

1. Filter outcomes
2. Inspect operation detail
3. Export/redact if supported

### Pass criteria

- Manager-only vs suite-wide labeled
- Outcome terms explained

### Fail criteria

- Jargon audit

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-15: Vault UI

**User job:** Store credentials safely

### Steps

1. Create vault passphrase
2. Confirm/loss warning
3. Unlock/lock/refresh
4. Use credential launch binding

### Pass criteria

- Confirm passphrase
- Lock state clear
- Secrets redacted

### Fail criteria

- No confirm or secret exposure

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-16: Setup tasks

**User job:** Generate valid setup

### Steps

1. Register machine/component/app
2. Try unsupported kinds/path/port/URL
3. Preview/validate/apply

### Pass criteria

- Only valid kinds
- URL normalization
- Diff/validation

### Fail criteria

- Invalid policy generation

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-17: Health consistency

**User job:** Trust status across pages

### Steps

1. Break path/port/service/app
2. Compare Overview/Agents/Services/Applications
3. Repair

### Pass criteria

- Same truth everywhere
- Cause/fix named

### Fail criteria

- Overview red Applications green unexplained

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-18: Filters search saved scopes

**User job:** Find resources at scale

### Steps

1. Many resources/machines/agents
2. Search/filter/clear/save scope
3. Filtered-empty state

### Pass criteria

- Active filters visible
- Clear action

### Fail criteria

- Filter-no-match looks data loss

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-19: Dialogs confirmations

**User job:** Avoid destructive mistakes

### Steps

1. Restart service, disable plugin, apply policy, delete/revoke
2. Cancel and confirm

### Pass criteria

- Exact consequence
- Cancel visible no-op
- Focus return

### Fail criteria

- Native/vague confirmation

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-20: Loading stale disconnected

**User job:** Know freshness

### Steps

1. Throttle/stop Manager APIs
2. Refresh
3. Restore

### Pass criteria

- Loading/stale/disconnected distinct

### Fail criteria

- Stale looks fresh

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-21: Mobile Manager

**User job:** Decide/repair from phone

### Steps

1. 390x844 Overview/Agents/Applications/Setup/Vault
2. Open menu/filters/dialogs

### Pass criteria

- No horizontal overflow
- Primary action reachable

### Fail criteria

- Menu pushes action away

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-22: Keyboard and screen reader

**User job:** Operate without mouse/vision

### Steps

1. Keyboard nav/dialogs/forms
2. Screen reader labels/status
3. Focus after rerender

### Pass criteria

- Contextual names
- Visible focus
- Status announced once

### Fail criteria

- Duplicate Inspect/Configure/Save

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-23: Theme contrast motion

**User job:** Use in dark/light/forced colors

### Steps

1. Toggle theme/OS modes
2. Check chips/focus/disabled/charts

### Pass criteria

- Contrast passes
- Status not color-only

### Fail criteria

- Focus/status disappears

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-UI-24: Long content and many rows

**User job:** Scan real fleet data

### Steps

1. Long names/paths/URLs
2. 100+ resources
3. Tables/cards/mobile

### Pass criteria

- Copyable IDs
- Actions visible

### Fail criteria

- Overflow hides action

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
