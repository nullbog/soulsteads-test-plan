---
type: "Test Journey"
title: "Manager guided setup"
description: "Soulsteads test plan concept: Manager guided setup."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/22-manager-guided-setup.md"
---

# Manager guided setup

## MGR-SETUP-01: Job-first wizard

**User job:** Choose outcome before products

### Steps

1. Sign in fresh Manager
2. Pick chat/board/PR/release/scoped/skill/scheduled/fleet job
3. Review checklist/prereqs/time

### Pass criteria

- Smallest stack recommended
- Limits before install

### Fail criteria

- Empty inventory or product list only

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-02: Read-only detection

**User job:** Detect existing tools safely

### Steps

1. Run detection on machine with Hermes/OpenClaw/CLIs/services
2. Review findings
3. Approve or skip changes

### Pass criteria

- No writes before approval
- Versions/paths/ports accurate

### Fail criteria

- Silent config change or false detection

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-03: Install from Software

**User job:** Install needed products easily

### Steps

1. Install Messaging/Workboard/Forge/Gateway/Skillstore/Router from Manager
2. Check staged/configured/running/verified states

### Pass criteria

- Pinned/checksummed
- State labels distinct

### Fail criteria

- Binary staged claimed ready

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-04: Configure policy automatically

**User job:** Avoid hand-edit TOML/JSON

### Steps

1. Run recipe setup
2. Preview generated policy/config diff
3. Apply and validate

### Pass criteria

- Valid policy
- Undo/repair path

### Fail criteria

- Manual TOML happy path or invalid generation

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-05: Connect chat wedge

**User job:** Set up Messaging/backend/chat app

### Steps

1. Install/configure Messaging
2. Connect backend
3. Optional Telegram/Slack/Discord
4. Send first message

### Pass criteria

- First reply verified
- Identity/boundary visible

### Fail criteria

- Connector archaeology blocks

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-06: Connect team board

**User job:** Set up Workboard identities/job

### Steps

1. Install/register Workboard
2. Create project/worker/reviewer/keys
3. Complete sample issue

### Pass criteria

- Guided identity/key issuance
- Evidence review Done

### Fail criteria

- CLI-only agent onboarding

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-07: Set up scoped actions

**User job:** Configure Gateway safely

### Steps

1. Choose policy template
2. Issue workload key
3. Test auto/approval/revoke

### Pass criteria

- Exact approval/audit
- Secret stays Gateway-side

### Fail criteria

- Broad credential sharing

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-08: Set up skills/workflows/models

**User job:** Configure Skillstore/Forge/Router

### Steps

1. Install/configure each
2. Run sample skill/workflow/alias checks

### Pass criteria

- Smoke verification per product

### Fail criteria

- Port-only readiness

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-09: Recipe verification

**User job:** Prove whole job works

### Steps

1. Run PR reviewer/release/triage/checker recipe
2. Inspect evidence links
3. Trigger failure/escalation

### Pass criteria

- End-to-end evidence
- Failure owner clear

### Fail criteria

- Manual relay between consoles

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-10: Pause resume repair

**User job:** Recover setup interruptions

### Steps

1. Interrupt wizard/install/service
2. Resume
3. Repair path/port/policy/app URL

### Pass criteria

- Progress persists
- Repair preview/verify

### Fail criteria

- Start over or ambiguous partial state

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-11: Attention and operate

**User job:** Operate after setup

### Steps

1. Create approval/blocker/failure/stale service
2. Open Manager attention queue
3. Act from mobile/desktop

### Pass criteria

- Unified owner/expiry/action queue

### Fail criteria

- Decisions scattered

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MGR-SETUP-12: Upgrade backup remove

**User job:** Maintain suite safely

### Steps

1. Backup
2. Upgrade one product
3. Verify recipe
4. Rollback/remove preserving state

### Pass criteria

- Version/state preserved
- Audit recorded

### Fail criteria

- Data/key loss risk

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
