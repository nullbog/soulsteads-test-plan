---
type: "Soulsteads Test Case"
title: "CHAT-SCOPE-01: Resolve provider links and retain the reviewed room"
description: "Executable Soulsteads test case CHAT-SCOPE-01."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-SCOPE-01"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 236
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector"]
x-soulsteads-role: "Enrolled Workspace owner and an isolated provider fixture operator."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["chat-reference-table", "private-workspace", "lookup-counter"], "required_roles": ["owner", "operator"], "required_build_keys": ["messaging", "chat-connector"]}
x-soulsteads-variants: ["telegram", "slack", "discord", "matrix", "mattermost", "whatsapp"]
---

# CHAT-SCOPE-01: Resolve provider links and retain the reviewed room

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Choose the correct conversation without discovering internal IDs by hand.

**Products:** Agent Messaging, Chat Connector

**Role:** Enrolled Workspace owner and an isolated provider fixture operator.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Prepare the valid references, canonical room A and controls for the selected provider from the table. Use a second operation counter on a fixture redirect target and a different host or configured prefix where applicable. Save only fixture connection details. Keep the connector disabled except where a running device is required.
- Use a sandboxed browser on the direct loopback Workspace. Instrument provider reads, membership changes, outbound posts and configuration writes.

### Steps

1. Open a normal chat and follow **Chat options → Manage chat apps**. Configure the selected app and enter the canonical room ID. Choose **Resolve chat**.
2. Resolve each valid link in the table separately. For an alias or invitation, inspect the fixture lookup and the selected account. For a numeric link with a message or topic suffix, record the resulting room and any omitted suffix.
3. Cancel the first selection. Resolve again, add A to the draft, resolve the same room a second way and review the list.
4. Save the scoped connector settings. Reload Configuration and read the stopped manifest privately.
5. Run `soulsteads-messaging workspace configure resolve-chat APP --json` on the same authorized host, supplying the link on private stdin. Compare with the saved selection.
6. Restart with the saved volume and reopen the same connector from the regular Configuration screen.

### Expected results

1. The picker shows the matching ID for this app. The saved room list, membership and prompt count have not changed.
2. Each supported reference yields exactly the intended room ID. Provider lookups use the saved connection and expected origin or prefix. Directly encoded IDs require no external service. A message or topic suffix does not become a room permission.
3. Cancel leaves the draft unchanged. Adding the same room never leaves duplicate effective permissions or adds room B.
4. The expected provider field contains the canonical selection. No invitation text, URL or additional room persists. The saved sender list and enabled state are unchanged.
5. The output names the same field and ID. Resolution alone never mutates the configuration or sends a message.
6. The reviewed room and account are still selected. The setup wizard has not reopened.

### Negative / recovery cases

- Resolve the control reference and a malformed link. The picker explains why the room is unknown without retaining the link. Existing room A stays intact.
- Send a fixture redirect, a lookalike host, user information in the URL, an encoded path separator and an oversized response. Verify that the redirect target sees zero requests and that no credential leaves the selected connection. For Matrix, verify that a foreign `via` hint cannot add a request. For Mattermost, verify the prefix and team mismatch independently.
- Simulate an unavailable lookup, restore the fixture and retry once. Only the successful response can be added.
- Start Discord with unrestricted conversations. Adding a resolved channel turns off **Allow any channel and direct messages** in the draft. Discard restores the original scope. Repeat and save to restrict admission to A. Entering A manually must have the same effect.
- Start Slack with one-to-one DMs disabled. Adding a resolved `D` ID narrows only the DM list. The DM switch stays off, the group list stays intact and an unapproved sender still cannot reach the agent.
- For Mattermost, resolve separate post links to a direct channel (`D`) and a group-direct channel (`G`) with an empty `team_id`. Each selects its matching channel without a team lookup. Neither link qualifies for a team-scoped thread command. Reject a direct channel with a nonempty team, a missing team field, a team channel with an empty team or a post whose channel ID disagrees with the returned channel.

### Pass criteria

- Browser and CLI agree for every applicable reference. Provider traffic is limited to the expected reads and persistence requires owner action.

### Fail criteria

- An unexpected ID is offered, the raw invite persists, a provider receives an unintended write or selected scope changes on a failed lookup.

### Blocked criteria

- A required emulator or linked-device fixture cannot return the provider-specific lookup result. Record the exact missing path.

### Evidence

- Masked input class, expected and actual ID digests, counts of reads and writes, draft and post-restart screenshots, CLI exit and manifest comparison.

### Cleanup

- Remove the test draft and credential store. Shut down the fixture consumer before disposing of the private workspace.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
