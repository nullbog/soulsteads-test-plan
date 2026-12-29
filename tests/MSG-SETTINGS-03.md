---
type: "Soulsteads Test Case"
title: "MSG-SETTINGS-03: Change the owner sign-in without resetting the Workspace"
description: "Executable Soulsteads test case MSG-SETTINGS-03."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "MSG-SETTINGS-03"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 245
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging"]
x-soulsteads-role: "Enrolled owner and independent browser session reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["private-workspace", "owner-login", "two-browser-sessions", "recovery-key", "existing-transcript"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["messaging"]}
x-soulsteads-variants: ["desktop", "narrow-mobile"]
---

# MSG-SETTINGS-03: Change the owner sign-in without resetting the Workspace

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Change the username and password chosen during first use and retain access to the same agent and conversations.

**Products:** Agent Messaging

**Role:** Enrolled owner and independent browser session reviewer.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** desktop, narrow-mobile

### Preconditions / fixtures

- Enroll an owner on disposable loopback storage with one existing transcript and a separate recovery key. Use two owner sessions and an integration session. Exercise 1280×800 on desktop or 390×844 and 320px reflow on mobile.
- Capture the test agent, saved connector settings and prior transcript digests. Use temporary distinct sign-in values, never production credentials.

### Steps

1. Open **Owner account** in an ordinary signed-in chat. Enter draft values, cancel and reopen it.
2. Submit unequal new passwords and then an incorrect current password. Test the integration session’s access to the change action.
3. With an unsent draft present, review the sign-out warning and cancel. Return to the original chat and resolve the draft before proceeding.
4. Enter the correct current password, choose a new username and matching new password, and save once.
5. Request a protected route from both old browser sessions and the prior integration session. Restart Messaging and sign in with the new username and password.
6. Compare the original conversation and settings. Check that an authorized new integration session can still be opened with the independent recovery key.

### Expected results

1. The modal is reachable by touch and keyboard. Cancel clears private inputs and preserves the original sign-in and chat.
2. Both invalid changes are refused. A session using the integration key cannot update the owner. No password appears in returned data or diagnostics.
3. The owner can leave without losing the draft. No account or session has changed.
4. A single confirmed update ends the active session. The sign-in screen returns, sensitive form values are cleared and no new enrollment code is needed.
5. The previous sessions no longer authorize access. The old sign-in is rejected and the new one works after restart.
6. The same owner’s agent and history remain available. The key still supports its original integration role and does not acquire owner credential privileges.

### Negative / recovery cases

- Close the dialog with Escape, end the session from a second browser during editing and simulate one unconfirmed save. The dialog must not retain private inputs after access ends or assume an uncertain change succeeded. Recheck through the ordinary sign-in path.

### Pass criteria

- A verified owner can replace sign-in details without re-enrollment, loss of history or any surviving old browser session.

### Fail criteria

- A different session can replace owner credentials, private values persist in the form, history is replaced, or an invalid change takes effect.

### Blocked criteria

- A separate disposable owner, second browser context, independent integration key or durable restart fixture is missing.

### Evidence

- Masked control state, terminal status of each change, old session response codes, post-restart account and history comparisons, and the independent recovery outcome.

### Cleanup

- Sign out the new sessions, revoke only disposable access and remove the isolated storage and test browser contexts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
