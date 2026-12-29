---
type: "Soulsteads Test Case"
title: "CHAT-SCOPE-05: Browse channels from a saved account and select more than one"
description: "Executable Soulsteads test case CHAT-SCOPE-05."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-SCOPE-05"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 240
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector"]
x-soulsteads-role: "Enrolled owner and an operator of a disposable provider fixture."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["private-workspace", "provider-directory", "lookup-counter", "draft-and-save-baseline"], "required_roles": ["owner", "operator"], "required_build_keys": ["messaging", "chat-connector"]}
x-soulsteads-variants: ["telegram", "slack", "discord", "matrix", "mattermost", "whatsapp"]
---

# CHAT-SCOPE-05: Browse channels from a saved account and select more than one

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

**User job:** Pick the exact conversations a bot should use without copying internal IDs or granting it new access.

**Products:** Agent Messaging, Chat Connector

**Role:** Enrolled owner and an operator of a disposable provider fixture.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Use a fresh 390×844 owner browser, an integration session and two separate fixture accounts. Include at least two eligible rooms with the same displayed name, several records that must be filtered, a manually selected ID and an eligible sender. Instrument directory reads, membership changes, prompts and outgoing messages independently.
- For Slack, expose types with independent read scopes, a missing scope before a successful typed page and a fixture cursor cycle. For Discord use three guilds, more than 24 visible channels in the first, one guild whose channel read fails, and a later readable guild. Include role and member denies, a duplicate channel label, and an accessible thread. For Matrix include an unjoined room and a joined room without a readable name. For Mattermost use at least 26 active channels across two teams, duplicate channel labels and one archived channel. Test missing team metadata separately.
- Feed Telegram's single fixture consumer eligible, ignored and duplicate updates, including a private sender name. Reconnect as another fixture bot and advance the clock beyond one hour. For WhatsApp use an isolated linked-device capability with two participating groups, a community parent, and hidden and suspended groups. Recheck while disconnected and on a different device. Use disposable accounts or synthetic provider events for this case.

### Steps

1. Open **Chat options → Manage chat apps** from an ordinary signed-in chat. Stage the account and verify the initial access state before asking for a list.
2. Select **Browse channels** or Telegram’s **Browse recent chats**. Check the provider requests, account, exact IDs, room types and displayed names.
3. Filter by part of a name, select the first matching room, clear the search and load a second page where available. Search by exact ID and add another room.
4. Hide the list. Inspect the typed IDs and the saved configuration separately. Discard the draft, reopen the list and select the same pair again.
5. Save and restart with the same state. Reopen the connector and replay the two chosen rooms, the original manual room, the excluded room and a denied sender in a chosen room.
6. Run `workspace configure list-chats APP --json --pages 2` from the matching private host. For Telegram check the CLI explanation, then reopen **Browse recent chats** after restart.

### Expected results

1. No directory is read automatically. New unsaved credentials cannot query the previous account. Browsing becomes available after saving the required connection. The previous room and sender policies are unchanged.
2. Slack separates one-to-one `D` IDs and retains the partial indicator after a missing read scope. Discord includes only visible text or announcement channels and labels their guild where available. Matrix shows joined rooms and falls back to an ID for unnamed rooms. Mattermost uses team labels when available, omits archived channels, and hides names in private conversations. Telegram shows only recent admitted rooms for the active bot and excludes private names without starting a second poller. WhatsApp shows ordinary participating groups. Its inventory request asks for neither participants nor descriptions and does not read contacts or history.
3. Search stays local to the loaded pages. Selection survives filtering and pagination. Duplicate names have distinct IDs and available server or team context. Later guilds remain reachable after an unavailable Discord guild when a continuation exists. No form submission, duplicate selection or horizontal scrolling occurs.
4. The draft contains the original manual ID and both additions exactly once. No save has occurred. Discard restores the exact baseline. Repeating the selection produces the same draft.
5. Canonical IDs alone are persisted. Only the three authorized rooms accept the eligible sender, subject to the existing reply policy. A denied sender remains excluded. No DM switch, account grant or connector enablement changed implicitly.
6. CLI results agree with the eligible inventory in the requested pages and identify a partial result. An active WhatsApp directory is available only through its running linked-device capability. Listing leaves the manifest unchanged. Telegram directs the owner to links or the running owner's recent chats. The original in-memory entries are gone after process restart, and a different bot cannot see the previous bot's entries.

### Negative / recovery cases

- Request the directory from an integration session, with an old revision or using a continuation from a different agent, connector or signed-in browser. None returns a directory page. A fresh owner query recovers.
- Remove a read scope, repeat a Slack cursor, delay the provider and try an unreachable server. Show an incomplete or unavailable result with the direct link or ID alternative. A failed read, expired continuation or hidden panel cannot replace the existing draft. A cursor cycle must stop rather than asking for the same page repeatedly.
- Remove Mattermost's team-name response while retaining channels. The same channel IDs are visible with channel names. On WhatsApp, reject another device's continuation and a disconnected session without connecting or pairing during the lookup.
- Verify that markup in a synthetic display name renders as text, no room name or provider token is copied to the manifest or general configuration response, and that signing out removes all visible entries.
- In a scope where an empty list would admit all chats, uncheck the final saved room. The picker must explain the consequence and keep the restriction intact until a deliberate scope change.

### Pass criteria

- Explicit browsing, multi-select and discard are independent of approval, activation and delivery. All selected IDs survive save and restart without widening the audience.

### Fail criteria

- A hidden conversation is exposed, a page belongs to another account, a draft is silently lost, a denied event prompts the model or listing itself consumes an update, joins a room or sends a post.

### Blocked criteria

- The isolated provider cannot represent the selected account, identity, pages or active device. Record the missing capability and do not substitute another provider.

### Evidence

- Masked directory and draft screenshots, page sizes and initial and final ID digests, per-method read and write counts, CLI exit, restart result and admission matrix. Exclude raw names, cursors, credentials and invitation URLs.

### Cleanup

- Revoke disposable grants, close both browsers, stop the synthetic consumer and delete only the test volume and directory fixture.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
