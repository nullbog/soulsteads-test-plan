---
type: "Soulsteads Test Case"
title: "MSG-SETTINGS-01: Reopen every onboarding setting from a signed-in chat"
description: "Executable Soulsteads test case MSG-SETTINGS-01."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-SETTINGS-01"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 243
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector"]
x-soulsteads-role: "Enrolled owner of one temporary Workspace with an independent evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["private-workspace", "owner-login", "directory-grant", "onboarding-inventory", "two-browser-sessions"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["messaging", "chat-connector"]}
x-soulsteads-variants: ["desktop", "narrow-mobile"]
---

# MSG-SETTINGS-01: Reopen every onboarding setting from a signed-in chat

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Manage the same agent after first use without resetting setup, the owner account or the transcript.

**Products:** Agent Messaging, Chat Connector

**Role:** Enrolled owner of one temporary Workspace with an independent evidence reviewer.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** desktop, narrow-mobile

### Preconditions / fixtures

- Complete the first-run walkthrough once in the target browser. Record each offered setting, label, default and host policy. Capture the ID of a completed direct chat and a separate unsent draft.
- Use an owner password session, an integration-key session, an approved secondary directory label and a second browser with an older revision. Use 390×844 for the mobile variant and check 320px reflow.

### Steps

1. Reload into the normal chat, open **Configuration** and map every recorded onboarding setting to its everyday path.
2. Open **Chat options → Manage chat apps** and edit a disabled app’s narrow access list and write-only credentials. Switch cards and return.
3. Use **Chat options → Change agent directory**. Choose the approved label, save it, review pending restart and restart the same installation.
4. Edit a behavior setting and cooldown. Check browser attachment limits, Agent Network and settings storage where the selected host exposes them. Save one change and discard a separate draft.
5. Attempt the same protected save from the older revision and check the integration-key session. Then sign out and request configuration anonymously.
6. Sign back in, restore the original directory if necessary and return to the earlier conversation. Check navigation at the target width.

### Expected results

1. The owner can revisit the backend, backend choices, native model and protocol, key replacement, model and effort defaults, agent directory and all connector cards. Host-managed choices explain the required host action.
2. The correct agent and app stay selected. Non-secret unsaved fields survive navigation or the owner receives a discard decision. No saved secret appears as a field value or in read responses.
3. The saved label is shown. A new session uses the approved working directory, confirmed by the backend. An earlier session retains its recorded path or offers recovery instead of silently moving.
4. Saved values persist independently. Discard restores the correct previous value. Unrelated drafts and settings remain intact.
5. Stale data cannot overwrite a newer save. Owner-only credential actions are unavailable to the integration session. Anonymous access returns 401.
6. The original user and turns are retained. Controls are reachable by keyboard or touch without clipped actions or page-wide horizontal scrolling. No onboarding reset is required.

### Negative / recovery cases

- Cancel an unfinished edit, force one failed save and reopen the panel. The owner can distinguish draft, saved and running values and retry without re-entering unrelated fields.
- Attempt an unavailable directory label through the normal selection API. No path or new grant is applied.

### Pass criteria

- Every setting offered during setup has an ordinary owner route or a clearly identified host restriction. Approved changes are persistent and reversible.

### Fail criteria

- An ordinary owner must repeat setup, an edited chat silently changes its binding, a secret is redisplayed, or saved and live states are indistinguishable.

### Blocked criteria

- Missing owner credentials, approved directory, expected launcher or target browser prevents testing a listed step.

### Evidence

- Onboarding-to-Configuration mapping, viewport, masked before/after screenshots, revision status, selected agent and chat digests, working-directory proof and sign-out status.

### Cleanup

- Restore the saved baseline, revoke disposable credentials and remove only test accounts, directories and browser contexts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
