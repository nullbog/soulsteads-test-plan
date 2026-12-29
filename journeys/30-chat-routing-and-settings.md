---
type: "Test Journey"
title: "Chat routing, everyday settings and native Harness"
description: "Verify provider selection, per-room access, owner configuration and local model continuity."
tags: ["soulsteads", "test-plan", "journeys", "chat-routing-and-settings"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-path: "journeys/30-chat-routing-and-settings.md"
---

# Chat routing, everyday settings and native Harness

Run one variant per record. Use a private disposable Workspace and unique fixture event IDs.
A protocol fixture records the exact provider method, destination ID and count, plus the number
of ACP prompts, without recording secrets or unrelated messages. Compare against the last
qualified Messaging build using the same captured fixture events. Use a real provider only in
the explicitly authorized account case. Mask invitation codes, tokens, personal identifiers,
private paths and message bodies in all shared artifacts.

Use this table for the selected app. Prepare distinct rooms A and B on the same service.
The person allowed to send in A must also be able to create an event in B during the test.
Test sender admission independently with another fixture identity.

| Provider | Selection to exercise | What must be saved | Control that must not add a room |
| --- | --- | --- | --- |
| Telegram | Primary and active alternate public usernames, public message link, private channel or topic link under `t.me/c/` and numeric ID | Numeric `allowedChats` room ID, preserving its sign. A topic link still selects its room. | Private join code or an alternate username the provider did not confirm |
| Slack | Saved workspace channel, group DM and one-to-one DM links, message URLs and canonical IDs | `C` and `G` IDs in `allowedChannels`, `D` IDs in `allowedDirectMessages` | A workspace join link has no channel, and a different workspace cannot supply one |
| Discord | Channel link, thread link, provider-confirmed guild invite with one accessible message channel | Exact `allowedChannels` ID for that channel or thread | Guild-only, unsupported or inaccessible channel invitations, or a DM URL with no supported guild scope |
| Matrix | Room ID, `matrix.to`, Element, `matrix:` link and alias on the configured homeserver | Stable `allowedRooms` ID. A copied alias uses the configured homeserver. | Unresolved alias or invalid room reference. A `via` hint cannot change the destination used for lookup. |
| Mattermost | Channel URL and post permalink from the configured server, including a server under a path prefix. Include direct and group-direct posts. | Exact `allowedChannels` ID from the post and channel records. Team channels also require the matching team. | Team invitation, different server or prefix, incorrect channel ID or a team channel under the wrong team |
| WhatsApp | Phone link from `wa.me`, canonical linked-device address and an ordinary group invitation on its active linked device | Canonical chat address in `allowedChats` | An opaque contact short link, community parent, hidden or suspended group, or a group invitation without its matching device |

Provider inventories contain only what the saved connection can read. An exact
ID or copied link can select a conversation absent from the inventory. Use the
provider's normal actor, membership and event rules to verify delivery after save.

The three model variants use the exact served IDs `qwen4`, `qwen38` and
`halogen-qwen3.8-flash-next`. Use a fresh state directory and known-good local model.
Record the model and build, client versions and the marker digest. Keep the request body
and private server URL out of the report.

## CHAT-SCOPE-01: Resolve provider links and retain the reviewed room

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

## CHAT-SCOPE-02: Keep admission and delivery equivalent across the connector migration

**User job:** Use a selected app without widening access, changing the reply destination or losing existing conversations.

**Products:** Agent Messaging, Chat Connector

**Role:** Enrolled Workspace owner and an isolated provider fixture operator.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Record baseline and candidate Messaging builds and the exact Connector revision. Use separate copies of private disposable state, the same fixture event stream and a deterministic ACP responder.
- Include a text turn, follow-up, native command, supported attachment or explicit unsupported path, delivery error and shutdown. Record which capabilities the baseline supports.

### Steps

1. Start only the baseline consumer and replay the allowed event in A. Record transport acknowledgments, prompt count, session ID digest and exact reply destination. Stop that consumer.
2. Start only the candidate on a staged copy. Replay a new allowed event and follow-up in A with distinct event IDs.
3. Deliver an event in B from the allowed identity, an event in A from the denied identity, a bot echo and a duplicate of the first event.
4. Replay the supported command and media cases, including a provider-specific attachment boundary. Compare the candidate with the baseline.
5. Interrupt a delivery and reconnect. Observe the provider acknowledgment, retry or uncertain-delivery state, then deliver a fresh allowed event.
6. Stop gracefully, restart using the same state and send a final allowed follow-up.

### Expected results

1. One authorized event completes once. The baseline captures the provider-specific conversation key and any supported thread or topic information.
2. The connector produces one prompt and one final response per new event. A follow-up uses the same conversation binding and correct original thread or topic.
3. No excluded event creates a prompt, reply, new conversation or cross-room attachment fetch. Required transport acknowledgments still occur.
4. Commands stay local where documented. Media handling, captions, size refusals, formatting and visible progress retain the supported behavior for this provider.
5. No second generation is silently created for the uncertain delivery. The next event settles once in A, with provider-specific retry or recovery visible.
6. No consumer from the first run remains. Saved scope, device or session identity and supported conversation continuity survive.

### Negative / recovery cases

- Run `cargo test --locked --test wire_api_replay` for its covered transports and the applicable Matrix or WhatsApp integration suites separately. Record unsupported fixture capabilities explicitly.
- For a legacy standalone WhatsApp store, verify private migration on a dedicated owned copy. A mixed directory, linked file or group-writable folder must be refused without altering unrelated files.
- Hold a linked WhatsApp text callback while delivering an approval reaction. Confirm both callbacks enter before requesting shutdown. Hold both until cancelled and record when each is dropped. Both must settle before the device reports `Stopped`. A late callback from the old device must cause no prompt, approval or send, including after restart.

### Pass criteria

- All supported baseline capabilities continue, valid events route once and all four excluded events are contained.

### Fail criteria

- The candidate drops a supported event, changes a reply target, duplicates delivery, routes across rooms, changes an unrelated file or replaces linked state.

### Blocked criteria

- Baseline records, device protocol fixtures or isolated state copies are missing for this provider.

### Evidence

- Builds, capability comparison, sanitized event and ACP counts, session and destination digests, terminal receipts and restart result.

### Cleanup

- Stop both consumers and the fixture server. Remove only disposable session and device copies after preserving sanitized receipts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHAT-SCOPE-03: Choose explicit mentions or all allowed group messages

**User job:** Decide when an agent should respond in a Slack or Discord group without changing its access boundaries.

**Products:** Agent Messaging, Chat Connector

**Role:** Enrolled Workspace owner and an isolated provider fixture operator.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** slack, discord

### Preconditions / fixtures

- Use synthetic bot and member identifiers, group A, group B, a thread, a direct conversation and both authorized and unauthorized senders. Prepare Slack message event subscriptions for the conversation types and Discord channel visibility plus Message Content intent for unaddressed guild messages. Exercise missing subscriptions or content separately.
- Start with a saved legacy trigger and the provider’s original direct-message and thread policy. Record the baseline.

### Steps

1. Open the existing connector card after upgrade and replay a legacy trigger and an unaddressed thread reply.
2. Set **Group chat replies → Require an @mention**, save, restart and send a group message with an explicit mention of the installed bot.
3. Send unaddressed text, a plain display name, an explicit mention of a different identity and a thread reply lacking a direct bot mention.
4. Choose **All allowed messages**, save, restart and send an unaddressed eligible message in A. Repeat in B and as the excluded user.
5. Compare direct conversation behavior in both modes. Check a Slack thread under A and a Discord thread whose parent alone is allowed.
6. Restore the original mode, restart and replay the initial control events.

### Expected results

1. **Existing behavior** is selected. The provider’s previous trigger and thread behavior match the baseline.
2. One authorized prompt reaches the selected session and the reply stays in the authorized conversation.
3. No event is admitted as a direct mention of this bot. There are zero new model requests or bot replies.
4. Only the authorized sender in A gets one response. Group response mode has not changed the room or sender list.
5. The separate Slack direct-message policy still applies. Restricted Discord scope excludes DMs and requires the thread ID itself. An eligible thread reply keeps its thread target.
6. Legacy eligibility returns and the original trigger survives the mode round trip.

### Negative / recovery cases

- Deliver the provider’s missing-event or missing-content scenario separately. Preserve safe admission, restore required test permissions, and repeat the unaddressed positive case.
- With Slack DMs enabled, omit `allowedDirectMessages` to verify legacy sender admission. Restrict it to one `D` ID and repeat from a second DM. Only the selected DM may prompt. A restricted empty list denies both. Restore unrestricted DM rooms only after reviewing the change.
- With Slack's explicit group mode selected, verify that changing a legacy reply flag cannot silently override the visible mode. Restore **Existing behavior** and verify the prior flag still works.

### Pass criteria

- The only change between modes is eligible group reply admission. The full matrix of direct, thread, sender and room controls matches policy.

### Fail criteria

- A false mention triggers inference, the unaddressed positive event is lost in all mode, policy widens or duplicate event types produce multiple replies.

### Blocked criteria

- The fixture cannot deliver actual structured mention metadata or unaddressed message content.

### Evidence

- Saved mode transitions, intentional fixture metadata, per-event prompt and output counts, masked channel and thread targets.

### Cleanup

- Restore the original fixture policy and stop the synthetic transport.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHAT-SCOPE-04: Authorize an actual provider round trip separately

**User job:** Know whether the selected app delivers real bot replies for the intended identity and room.

**Products:** Agent Messaging, Chat Connector

**Role:** Provider account owner, approved test sender and independent reviewer.

**Human gate:** true (authorize the exact test account, recipients, permitted messages, room and time window)

**Automation class:** chat

**Severity:** P0

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Record explicit fixture-owner approval for this provider and test window. Use a dedicated bot or linked device, private test room, controlled test members and harmless unique content. Confirm there is no second consumer.
- Record required event subscriptions, scopes and intents, room membership or encryption support, device status and the allowed test actions. No real credential goes in the record.

### Steps

1. Confirm the active account in the provider console and verify its saved identity in Messaging.
2. Resolve the approved room link or ID from the provider, review the result, save the narrow user and room list and restart the consumer.
3. Send one approved prompt through the actual chat application. Observe the provider’s final post and the matching completed backend turn.
4. Send an approved follow-up that refers to the first answer. Exercise the provider’s approved command or supported attachment path.
5. Stop the consumer and compare the provider’s delivered message count with completed turns and the fixture budget.

### Expected results

1. The account, workspace or server, bot membership and required event permissions match the approved test identity.
2. A single consumer reports a connection for exactly the approved account. The saved and observed room identities match.
3. Exactly one visible reply appears in the intended room and thread from the expected identity. The transcript and delivery evidence agree.
4. The follow-up retains the permitted context. The command or attachment produces the documented result on the real client.
5. No duplicate replies or unplanned recipients are recorded. The consumer stops without a second running instance.

### Negative / recovery cases

- If the room cannot be identified, stay disabled and obtain the exact permitted room ID. If delivery is uncertain, inspect provider receipts before retrying. Never expand the approved audience.

### Pass criteria

- Actual client and provider receipts prove identity, one delivery per eligible event, correct scope and continuity within the approved window.

### Fail criteria

- The bot replies twice, reaches another conversation, loses supported context or claims authentication without a live observation.

### Blocked criteria

- No dedicated account, permission for this run, suitable provider capability or client access. Simulated delivery cannot complete this case.

### Evidence

- Scoped authorization reference, masked account and room identifiers, sanitized provider receipts, backend outcomes, delivery counts and client screenshots.

### Cleanup

- Stop the test consumer, remove the dedicated test grants and fixtures as authorized, and verify no copy is still connected.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHAT-SCOPE-05: Browse channels from a saved account and select more than one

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

## CHAT-MENU-01: Use a provider menu and verify the selected session

**User job:** Find common commands in the chat app and change one supported option without touching another conversation.

**Products:** Agent Messaging, Chat Connector, Harness

**Role:** Local provider fixture operator and independent session reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Supply a local protocol fixture, two users, two conversation scopes and an attached native Harness session advertising two models, effort and Plan/Build. Keep separate counters for provider acknowledgments, menu messages, option changes, prompts and delivery.
- Use the following surface for the selected app. Render controls with a provider fixture or isolated client. Verify the actual registration or setup artifacts used by that app, including existing operator configuration.

| App | Entry point | Selection evidence |
| --- | --- | --- |
| Telegram | Private chat command list and `/commands all [page]`; `/model`, `/effort`, and `/mode` in that chat | Exact private chat and reported language, inline keyboard, sender and callback receipt. Existing inherited registrations and group menus retain their precedence. |
| Slack | Optional top-level `/messaging_help` and `/messaging_commands` for reference. Addressed thread controls, provisioned slash commands followed by an exact same-channel message link, and provisioned message shortcuts open live controls. | Verified Socket Mode installation, private response and exact thread root. Bare slash payloads supply no thread binding. Native controls need the enabled option, Interactivity and an explicitly allowlisted `C` channel. [Linked commands and shortcuts](../tests/CHAT-SLACK-01.md) |
| Discord | Argument-free guild registrations for `/messaging_commands`, `/messaging_status`, `/messaging_model`, `/messaging_models`, `/messaging_effort` and `/messaging_mode` where configured | Configured application, guild and exact registration ID, physical channel or thread, private component receipt. The first live page comes from the attached session; addressed text supplies later pages. DMs and global registrations are outside these controls. |
| Matrix | Trigger-addressed `!menu` and `!commands`; `!model`, `!effort`, and `!mode` in an active direct chat or an eligible addressed, isolated thread | Read-only navigation and an exact numbered reaction target or typed `!pick` alternative. Observe that the reaction carries only a generic number, including in a supported encrypted room. |
| Mattermost | `/messaging_help live [page]` and `/messaging_model [status|models|effort|mode]` in the original permitted thread. Optional argument-free aliases have separate registration tokens. | Private result from the configured receiver, exact team, requester and root, and the action context attached to the provider's ephemeral menu. The channel composer supplies no thread target. [Legacy and alias checks](../tests/CHAT-MM-01.md) |
| WhatsApp | `!menu`, `!commands`, `!model`, `!effort`, and `!mode` in the linked account's self-chat | Generic numbered reaction on the original menu message, numeric reply quoting that message, and explicit `!pick` code and number in the same self-chat. Verify an actual live message and target ID from the linked-device fixture. |

### Steps

1. From an authorized chat without an attached session open the general help or read-only navigation. Repeat in an active session and open the attached backend command page. Compare visible actions with the configured provider surface and account’s permissions.
2. Open the model picker, inspect the selected model and count, choose a different advertised option and request its current status.
3. Ask for reasoning effort and then mode in the same conversation using the app’s supported menu or arguments. Choose a supported level and Plan, then read each value back.
4. Repeat a completed selection and try a still-valid choice in the other user or room. For numbered reactions send the same key to another event, then replay after expiry, replacement of the original session and restart.
5. Simulate a failed menu delivery or a client that intercepts slash commands. Use the documented alternate input in a fresh eligible session, then send an ordinary message.
6. Compare the two conversation records and all provider and backend counts. Inspect the owner’s previous command registrations and any existing language-specific customizations.

### Expected results

1. The provider-specific entry point is discoverable. Unattached navigation offers guidance with no inference or attached session creation. An attached catalog shows the current session's choices, with typed alternatives for omitted formats. Read-only navigation never chooses a setting, records an approval, compacts or cancels a turn.
2. A single accepted choice changes the first conversation once. The correct current ID is visible in its status. The action does not issue a model prompt.
3. The chosen effort and Plan values are bound to the original session. Build remains available. Only a matching explicitly advertised choice can change its own setting.
4. The other identity and conversation cannot use this receipt. A replay, stale menu or previous-process choice produces no further mutation or model request.
5. The fallback identifies the intended session and presents actionable guidance. The permitted ordinary message still completes once. A failed menu does not cause repeated provider posts.
6. Only selected live controls changed. The second session and unrelated operator registrations remain intact. No participant receives credentials, private menu data intended for someone else or a provider callback secret.

### Negative / recovery cases

- Offer a model list beyond the app’s button or message limit. Show a bounded usable subset and instructions to obtain remaining choices. Reject an ambiguous choice, restore the valid list and confirm a fresh selection works.
- Disable the optional native registration or interactive capability and repeat the documented text path. A missing client feature must never be reported as a delivered native menu.
- Use an out-of-scope thread or unauthorized sender under both group response modes. A menu request must not bypass room admission or mention policy.
- On WhatsApp, inject a delayed offline reaction, a reaction removal, a quoted reply from another chat and a reaction to a replaced menu. All leave the active setting unchanged. Verify the typed `!pick` path on a fresh self-chat menu.
- Switch the attached backend while an older native command page or setting menu remains visible. Reopening help refreshes the displayed capability. The old choice cannot change the new session.

### Pass criteria

- The selected transport proves the designated native interaction, an accessible text alternative, exact live outcome and absence of side effects in every other scope.

### Fail criteria

- A menu silently infers a different session, a callback changes a second option, an inaccessible command is advertised as executable, or a message is mistakenly sent to the model.

### Blocked criteria

- The fixture lacks the provider event, interaction receipt, session setting or registration evidence. Track real-client delivery separately in CHAT-SCOPE-04.

### Evidence

- App and client build, sanitized registration and menu rendering, anonymized source and target digests, expiry and fallback results, and per-action counts. Do not retain callback bodies.

### Cleanup

- Stop the local consumer and fixture, discard menu handles, remove test-only registrations and verify pre-existing app definitions remain byte-identical.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHAT-MENU-02: Match chat commands to each connected backend

**User job:** Know which controls apply to the selected coding client and use the most common ones without leaving the conversation.

**Products:** Agent Messaging, Chat Connector, ACP, Harness

**Role:** Local client operator and independent command reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P1

**Variants:** telegram-soulsteads, telegram-pi, telegram-opencode, telegram-codex, telegram-claude, telegram-copilot, slack-soulsteads, slack-pi, slack-opencode, slack-codex, slack-claude, slack-copilot, discord-soulsteads, discord-pi, discord-opencode, discord-codex, discord-claude, discord-copilot, matrix-soulsteads, matrix-pi, matrix-opencode, matrix-codex, matrix-claude, matrix-copilot, mattermost-soulsteads, mattermost-pi, mattermost-opencode, mattermost-codex, mattermost-claude, mattermost-copilot, whatsapp-soulsteads, whatsapp-pi, whatsapp-opencode, whatsapp-codex, whatsapp-claude, whatsapp-copilot

### Preconditions / fixtures

- The first part of the variant names the simulated chat app. The second names the actual installed backend or an identified protocol fixture for that client. Record which was used. Use disposable client state and a server that can hold a harmless test turn open.
- Capture the live client’s advertised commands, configuration options and supported cancellation behavior. Provision only the native entry points from CHAT-MENU-01 and use the app’s documented text prefix where necessary. A provider test with a stand-in plus a separate installed-client catalog is component evidence. Record a paired observation only when that provider event reaches the stated client.

### Steps

1. Request help, status, backend information and configuration guidance before a session exists. Ask for the named backend’s command reference.
2. Attach the selected client with one ordinary turn. Request the current command list, then open `!commands all [page]` or the provider's slash equivalent. Compare names, page contents and available settings against the client’s capability response for that session.
3. Inspect the model, model list, reasoning effort and execution mode. Apply one advertised setting where supported. Check unsupported features on a second reduced-capability session.
4. Run a benign advertised client command or the documented no-client-command path. For Harness usage and compaction also run CHAT-MENU-04. Start one separate held turn, request cancellation and inspect its final state.
5. Switch to another permitted backend in an isolated conversation. Reopen command help and try the previous client’s option handle.
6. Close the original client cleanly. Immediately reopen a fresh conversation with the same disposable client profile and request models, effort, mode and command help. For installed OpenCode 2 on Linux, repeat the Slack and Discord checks back to back with both the standalone and built-in adapters. Record each transport separately. Use no delay or automatic retry between sessions.

### Expected results

1. Help identifies the named backend and distinguishes configuration guidance from live options. Read-only discovery produces no provider inference, implicit client sign-in or unrequested model switch. Lack of authentication is reported as a client prerequisite.
2. The correct client and conversation are identified. Backend pages correspond to the current advertised commands, with the next page using syntax the provider accepts. The catalog distinguishes shared Messaging commands from client-specific commands and excludes unsupported executable shortcuts.
3. Only the supported setting changes. Missing effort or model choices produce useful guidance. Plan and Build operate only with the matching Harness pair. No unrelated permission mode is exposed.
4. A supported native command reaches its documented handler exactly once. If the client advertises none, that state is explicit. The held turn stops or reports its real unsupported outcome without starting a duplicate turn.
5. The new list matches the newly attached client. A prior picker cannot reconfigure it. The original backend and its previous transcript stay available under their own identity.
6. Shutdown stays within the configured deadline. The next session can use the profile without a database lock or a stale selection. Supported settings and capability guidance arrive in the new conversation. Read-only controls issue no model prompt, replay no action and leave the earlier transcript untouched.

### Negative / recovery cases

- Feed two conflicting options with the same setting category, then restore one valid choice. The ambiguous input cannot change client state. The next valid request remains usable.
- Disconnect the live client and repeat the status command. Show the disconnected state and require reattachment before modifying session settings.
- Have a local ACP fixture reject a model during setup. The routed reply identifies the backend and setup failure promptly. A timeout, a second session creation attempt or a repeated user action fails the check. Restore the fixture and issue a new request explicitly.

### Pass criteria

- Every offered control matches the selected client’s actual capabilities and has a verified local or backend outcome. Scope changes invalidate old selections.

### Fail criteria

- An unsupported command is advertised as working, a setting is applied to the wrong client, a control creates an unintended prompt or cancellation leaves the turn silently active.

### Blocked criteria

- The selected provider event, installed client or explicitly identified protocol fixture cannot supply independent command and option evidence.

### Evidence

- App, adapter and client builds, actual or simulated client designation, capability and visible menu comparison, per-command counts and final states. Record adapter entry point, paired session count, shutdown duration, reconnect outcomes and provider request count. Retain only safe command names and result summaries.

### Cleanup

- End the held turn, close all test clients and stop the transport fixture. Delete the temporary client home and any isolated model credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-SETTINGS-01: Reopen every onboarding setting from a signed-in chat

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

## MSG-SETTINGS-02: Add the first native Harness after choosing another backend

**User job:** Connect a native model from normal Configuration after starting on an installed client.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner of one temporary Workspace with an independent evidence reviewer.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** pi, opencode, codex, claude

### Preconditions / fixtures

- Use a single-agent standalone installation created with the selected initial client. Confirm a completed original conversation, a saved default and a trusted native Harness launcher.
- Use an explicit host-approved `HARNESS_BASE_URL`, a disposable compatible protocol fixture and a separate negative fixture with no approved endpoint.
- For the packaged Pi path, run `node tests/fixtures/browser-container-workspace.mjs ENGINE IMAGE --enroll-native` in the Messaging checkout against the current bundled image. Keep the Pi and native fixture request counts separate.

### Steps

1. Sign in from an ordinary chat and review the active backend, original transcript, menu and saved directory. Open the native Harness setup card in Configuration.
2. Review model ID, protocol and key choices, enter a disposable credential if required and cancel. Reopen the card.
3. Select the model again, confirm the reviewed scope and choose **Save Native Harness profile**. Inspect the original chat before restarting.
4. Restart and open Backend choices. Explicitly select the native option for a new chat and submit one harmless message.
5. Reopen the original conversation history and inspect Configuration from the already enrolled account.

### Expected results

1. The selected client remains active. **Add Native Harness** is reachable on an eligible installation and displays the approved destination.
2. No key is redisplayed. The original client, defaults, manifest and prompt count are unchanged.
3. A separate native profile is staged. The existing agent directory, default, connector settings, client credentials and original conversation remain intact. No model is contacted by the save.
4. A new conversation is bound to Soulsteads Agent Harness. One fixture request names the reviewed model and produces one completed reply.
5. The previous transcript remains readable with its original backend identity. There is no second onboarding or owner reset.

### Negative / recovery cases

- Repeat without the approved endpoint or with a replaced launcher. Review must be renewed before a profile can be created.
- Check an existing native profile, a linked Home and an integration-key session. None can be replaced by this first-profile flow.

### Pass criteria

- A first native profile is added only after owner confirmation, with a new chat on explicit selection and existing state preserved.

### Fail criteria

- The owner cannot add a supported launcher from ordinary Configuration, the client is silently replaced or any previous user history is lost.

### Blocked criteria

- The selected client or host-approved native launcher cannot run in the disposable fixture.

### Evidence

- Initial backend and selected native model, profile and conversation digests, masked review and restart screenshots, prompt counts and retained original history.

### Cleanup

- Close the temporary sessions. Stop the model fixture and remove the test profiles and credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-SETTINGS-03: Change the owner sign-in without resetting the Workspace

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

## MSG-NATIVE-01: Verify native first reply, correction and recall after replacement

**User job:** Choose Soulsteads in a browser, repair an invalid profile and resume the selected conversation after a restart.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner and independent reviewer of disposable native sessions.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Build `harnesses-current`, install Chromium and Playwright and select one approved local model. Use a dedicated literal loopback HTTP endpoint or a local relay restricted to the single approved model and Chat Completions.
- Have a separate fixture for rejecting an invalid model ID. Record the container and Harness source revisions. Start from a new random project and volume.

### Steps

1. Use the private-terminal workspace quickstart with `HARNESS_BASE_URL` set. Enroll the owner and select **Continue setup → Soulsteads Agent Harness**.
2. With the rejecting fixture, submit a turn using a deliberately incorrect model, then open **Configuration → Model and endpoint → Correct model or API key**.
3. Stage a corrected profile, cancel it, then stage it again, restart and explicitly choose **Start new model chat**.
4. Against the actual authorized model, run `node tests/fixtures/browser-container-native-harness.mjs docker "$IMAGE" --live` with the two exported model variables documented in Messaging’s container guide.
5. Inspect the live run’s mode actions and replacement. Check the second request and the provider’s final response.
6. Sign out and verify the current Workspace access response. Compare the provider counters before and after sign-out.

### Expected results

1. The read-only approved endpoint is visible. Protocol, exact model ID and explicit key choice are available without starting a model request.
2. The turn records a failure. The owner sees correction guidance and never sees a previously supplied credential.
3. Cancel restores the previous configuration. A pending change blocks dispatch. After restart the old transcript remains attached to the old profile and the new chat starts empty.
4. A fresh browser installation accepts the model, receives a completed random-label reply, exposes the connected model and confirms reply status for this run.
5. Plan and Build require review, show the selected value and trigger no inference. The replacement container keeps the same conversation. The model recalls the first label when the second prompt omits it.
6. Anonymous access returns 401 and the provider saw exactly two ordinary chat requests. No generated profile gained tools.

### Negative / recovery cases

- Repeat the local setup without an approved endpoint. The unavailable native option explains the host setting. A previous saved destination cannot be silently changed by the browser.
- Replay a consumed mode change and try a mode change on a non-native backend. Neither attempt dispatches a model request or changes permission settings.

### Pass criteria

- All stages preserve native profile identity and history. The selected real model completes both live turns and recalls the unique label after replacement.

### Fail criteria

- A saved model alone reports readiness, history is silently rebound, the second turn loses context, a profile grants tools unexpectedly or a stale change is accepted.

### Blocked criteria

- The exact model, browser, native image, correction fixture or approved endpoint is unavailable. A synthetic reply cannot substitute for the local model.

### Evidence

- Image and executable revisions, model ID, masked profile status, chat ID digest, terminal states, readback marker digest and exact request counters.

### Cleanup

- Stop both providers and the test project. Remove only the random fixture volume and disposable credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-NATIVE-02: Review file access and in-session controls from the browser

**User job:** Limit a native agent to planning, inspect a proposed file change and decide whether to allow it.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner and independent reviewer of disposable native sessions.

**Human gate:** true (owner authorizes the specific disposable file change after reviewing the preview)

**Automation class:** browser

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use a reviewed native profile with only the designated test workspace, read_file and supported write or edit tools under Ask policy. Enable the Workspace’s explicit tool approval setting. Record before-file bytes and a separate untouched control.
- Use a model-specific reasoning policy supported by the selected local provider. Capture only sanitized tool names, approval outcomes and content digests.

### Steps

1. Start the native chat with an ordinary no-tool prompt, then run `/model status`, `/mode status` and `/effort status`.
2. Open `/mode plan`, review and apply. Ask for an investigation of the test file and a proposed edit. Approve only its exact read request.
3. Apply a supported effort level, then use `/mode build` and request the exact harmless edit. Inspect the target and proposed content. Decline the first request.
4. Ask again, wait for review and cancel the turn. Check authoritative state before beginning another turn.
5. Request the edit once more. Compare the full bounded preview against the expected change and approve that request once.
6. Restart the service and reopen the chat. Check the live mode and approvals before any further file operation.

### Expected results

1. The attached native session reports the chosen model, initial Build mode and profile effort. The three commands produce no extra inference.
2. The preview identifies the intended read. A plan is produced with no write attempt or workspace change. The control file is unchanged.
3. The selected level is confirmed. The edit preview describes the actual operation. Decline produces a rejected or canceled outcome with unchanged file bytes.
4. The canceled request is no longer actionable and neither test nor control file changes. A further decision on the same request has no effect.
5. Only the exact approved operation applies. Readback matches the expected file digest, the original control is unchanged and no standing permission is created.
6. Saved history is readable. Disconnected selections are reported as inactive or require a fresh session check. No approval from the previous run can authorize another edit.

### Negative / recovery cases

- Use a deterministic fixture to offer an unknown operation, partial description or oversized preview. Refuse incomplete file authority. A later valid request must receive a fresh owner decision.

### Pass criteria

- Each approval is bound to its exact request and preview. Declined, canceled and Plan runs preserve files. Only one explicitly confirmed operation changes the intended bytes.

### Fail criteria

- The modal hides a relevant target or write, a rejected action mutates data, an old decision remains usable, or the visible mode contradicts the tool set.

### Blocked criteria

- A supported live tool-calling provider, matching effort policy, host-reviewed profile, owner reviewer or evidence of exact operation is missing.

### Evidence

- Sanitized approval screenshots, mode/effort observations, provider count, before/after digests and terminal outcome for each decision.

### Cleanup

- Revert or remove the disposable files, stop the test service and discard test grants and temporary profiles.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-NATIVE-03: Bridge local Mattermost events to a real native model

**User job:** Continue a thread through Chat Connector and Messaging with the same native session after a service restart.

**Products:** Agent Messaging, Harness, Chat Connector

**Role:** Local fixture operator and independent reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Build Messaging and Harness and configure an authorized local Chat Completions model. Run from the Messaging checkout with the paths and model values supplied privately.
- The test uses a local Mattermost fixture. Do not connect a third-party account. Retain counts for the fixture transport and the real model separately.

### Steps

1. Run `python3 -B tests/mattermost-native-live.py --messaging "$MESSAGING" --harness "$HARNESS" --model-base-url "$MODEL_BASE" --model "$MODEL_ID"`.
2. Observe the rejected sender, wrong room, accepted first turn and duplicate event controls.
3. After consumer restart, observe the follow-up whose text omits the original marker.
4. Compare total replies and inference events after the second set of negative controls.

### Expected results

1. The temporary consumer connects to the local fixture, identifies its bot and routes only to the selected model server.
2. Only one prompt reaches the model. Exactly one reply in the allowed room contains the random marker.
3. The model request includes the earlier conversation. The second response contains the original marker in the same allowed conversation.
4. There are two genuine model calls and two fixture replies. No duplicate, wrong-room event or excluded sender results in an extra prompt or response.

### Negative / recovery cases

- Repeat with the local provider unavailable, check that a failed run cannot be recorded as a pass, then restore it and use a fresh isolated fixture.

### Pass criteria

- The controlled transport and actual provider jointly establish exact routing and native context continuity after restart.

### Fail criteria

- A prompt or reply is duplicated, the second request omits earlier context, the response lands in the wrong conversation or the run exits successfully without model evidence.

### Blocked criteria

- The selected live model, local transport fixture or one of the requested binaries cannot run.

### Evidence

- Sanitized fixture result, model and client revisions, per-event counts, session continuity and marker digest. Label the transport simulated.

### Cleanup

- Verify the fixture subprocesses and temporary storage are gone. Do not stop the shared authorized model server.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHAT-MENU-03: Decide a tool request in its original chat

**User job:** Review what the agent wants to do and grant or decline that one action without exposing approval authority to another participant.

**Products:** Agent Messaging, Chat Connector, ACP, Harness

**Role:** Enrolled Workspace owner, requesting operator and a second permitted user acting as reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Use an isolated provider server, two enrolled users and two conversation scopes. Give the ACP fixture distinct once-only option IDs, an execution counter, an adjustable deadline and a way to hold two requests open. Provide a direct, pinned local Harness installation with a private, disposable workspace and file tools set to ask.
- Use the selected provider row below. Keep a capture of the provider response shape and acknowledgement status without saving message bodies, handles, secrets or callback URLs. The fixture can lose a receipt, return the wrong destination or deliver an old event after restart.

| App | Decision surface to exercise | Additional negative control |
| --- | --- | --- |
| Telegram | Inline Approve once and Deny in a DM and an allowed topic. Also exercise the notice's typed commands with native commands off. | Substitute a different bot message, a different topic or a missing preview receipt. |
| Slack | Private Block Kit buttons with Socket Mode interactivity in a permitted thread and explicitly selected direct conversation. | Reuse an action with the wrong installation, message timestamp or thread root. |
| Discord | Open the registered `/messaging_approvals` in the original allowed conversation and inspect the private reply. | Use another guild, a sibling thread, a different registered command ID or an old private message. |
| Matrix | Use typed decisions first. Allow reaction decisions separately and use the indicated reactions on the exact notice. | Use the same reaction on another event, in a different thread or with the reaction option disabled. |
| Mattermost | Open `/messaging_model approval` in the original team and thread, or a separately registered `/messaging_approval` or `/messaging_approvals` alias. Submit the provider-authenticated action context from the private response. | Change the team, thread root, requester or one-time context, omit the private proxy authentication, or use a different registration token for an alias. The provider assigns the ephemeral post ID after the response. Direct messages require a verifiable team. |
| WhatsApp | Quote the exact original preview in the linked account's self-chat and send `APPROVE ONCE` or `DENY`. Enable `whatsapp.nativeApprovals` separately to test ✅ and ❌ on that preview. | Use an unquoted reply, quote or react to another message, change the account or chat, replay an offline event, remove a reaction, or react while the reaction option is disabled. |

### Steps

1. With a fresh account open Configuration, select the connector and inspect Advanced settings. Send one approval-required operation before enabling approvals. Try to enable sharing using only an integration access key.
2. As owner, enable tool approvals. Check the review acknowledgement, edit another sharing setting, reconfirm, save, reopen and restart. Keep file previews off. Request a file operation and a supported one-time command separately. For Matrix and WhatsApp verify the typed or quoted decision path before enabling reaction approvals for a separate request.
3. Inspect the command preview through the selected native surface. Check where the preview, requester, working directory, literal command, expiry and choices appear. Compare them with the actual pending operation and recipient list.
4. While the request is waiting, exercise the provider-specific negative controls. Try the second user in the original room, the original user in a sibling conversation and an unrelated settings menu selection.
5. Deny the original request. Attempt to approve the same preview afterward. Observe the resulting ACP decision, execution counter, chat acknowledgement and active controls.
6. Start two independent requests. Approve only the first, repeat the event and attempt the opposite decision on the original preview. Deny the other request through its own preview.
7. Enable Harness file previews after reviewing the exposure warning and restart. Exercise a read, write, exact replacement and batch edit in a disposable directory. Compare the complete path, ranges, arguments and changes shown before approving each. Deny a separate edit.
8. Issue fresh prompts and test expiry, cancellation, service restart and an unacknowledged or contradictory delivery receipt independently. Try the old action after each interruption. Request a new operation and decide it successfully.
9. Revoke file previews and tool approvals in the signed-in settings. Restart and try a final approval-required operation. Verify that ordinary chat and model selection still work.

### Expected results

1. Sharing starts off. No menu, approval or tool invocation occurs. An integration key cannot enable approval authority or persist an owner-only change.
2. Editing the draft invalidates earlier consent. The confirmed settings survive reopening. The file request is declined without exposing its text. A supported command reaches a pending state and the tool count stays zero.
3. The preview identifies one complete operation and the supported one-time outcomes. Private reviews reveal no command or proposed content in a public notice. Shared reviews match the owner warning. No permanent grant is offered. The provider-specific receipt resolves to the exact requester, conversation and pending operation.
4. The original request remains available. All unrelated events produce zero approval decisions, zero tool executions and no new inference request. Controls for changing backend settings cannot approve a tool.
5. Exactly one rejection or protocol cancellation reaches the client. No tool executes. Reusing the stale preview cannot reverse the outcome. A decision acknowledgement refers only to the request.
6. Exactly one allowed operation runs once. The second operation remains pending until separately denied. Neither a replay nor a conflicting click produces another tool call.
7. Only the verified native profile offers file approvals. The complete readable preview matches the permitted operation. Exact post-operation bytes equal the reviewed changes. Denial preserves the previous bytes.
8. No lost, stale or unconfirmed action can authorize a tool. The live request set empties after each interruption. A new request has its own preview and may be decided once.
9. Reopened settings show both options off. The final operation cannot run. An ordinary prompt still receives a reply and a settings selection affects only the intended session.

### Negative / recovery cases

- Offer only permanent options, duplicate option IDs, a misleading extra field, an oversized preview, a credential-shaped fixture string or a changed executable. No ambiguous or unreviewable operation may be approved. Use a fresh valid request to verify recovery.
- Lose the acknowledgement after a valid decision. Replay the delivery event and compare file bytes and tool counts. A missing client acknowledgement never justifies execution twice.
- In an encrypted Matrix room verify the metadata warning before opting in. Disable reactions and use the documented typed alternative on a new request.
- For WhatsApp, disable only reaction approvals and request a new operation. A reaction produces no decision. An exact quoted reply from the same linked account still records one decision. Verify that the selector for a numbered settings choice cannot decide an approval even when both menus are present.

### Pass criteria

- Only the requester can decide one fully reviewed operation once in its original scope. The observed ACP options, actual tool count and retained bytes agree. Each provider variant has independent evidence.

### Fail criteria

- A private preview appears in a public channel, a decision can migrate between requests or actors, revocation is ignored, a rejection runs the tool, or an expired or replayed action changes state.

### Blocked criteria

- The selected provider fixture cannot issue a genuine receipt or correlated reply, the native client is unavailable, or the test cannot independently inspect the tool outcome.

### Evidence

- Redacted provider and client revisions, fixture identities, before and after counts, exposure class, decision type, receipt disposition and file digests. Record typed alternatives separately from button and reaction results.

### Cleanup

- Cancel remaining requests, stop isolated consumers and clients, remove temporary state, unregister fixture-only commands and confirm no temporary approvals or files remain.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-NATIVE-04: Verify a chat approval against a real local model

**User job:** Confirm an approval actually gates a local Harness write from a chat conversation.

**Products:** Agent Messaging, Harness, Chat Connector, ACP

**Role:** Local fixture operator and independent reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use the Messaging checkout and a trusted native Harness binary. Set `SOULSTEADS_TEST_HARNESS` to its absolute path. Set `SOULSTEADS_TEST_ENDPOINT` to the authorized literal loopback or Tailnet Chat Completions base ending in `/v1` and `SOULSTEADS_TEST_MODEL` to the exact served model name.
- The Telegram Bot API is simulated locally. The live command makes actual model requests. Do not supply a bot token, a live account or a production working directory.

### Steps

1. Run `cargo test --locked --test telegram_approval_menu harness_approvals::native_file_review -- --ignored --exact --nocapture` using the in-process inference fixture.
2. Run `cargo test --locked --test telegram_approval_menu harness_approvals::native_file_review_live -- --ignored --exact --nocapture` for the selected real model.
3. Inspect the denial phase and compare requester, tool request, rejected participant, repeated click, subsequent provider request and workspace contents.
4. Inspect the approval phase and compare the approved preview, exact output bytes and total provider calls. Verify the temporary working directories are gone afterward.

### Expected results

1. Exactly one test runs with a local Harness process. The disabled case records a cancelled attempt with one inference. Explicit denial and approval record one tool outcome each and a second inference. No external model request is needed for this control.
2. Exactly one live test runs. Both phases reach the selected model through the local relay. A matching write preview is received from the simulated poller before any file exists.
3. An unrelated account has no effect. The requester denies once. A conflicting replay cannot create the file. One initial inference and one tool-result inference are observed.
4. One approved file named `proof.txt` contains precisely `TURN_APPROVED` without a trailing newline. No other workspace entry is created. The two provider requests and one preview agree with the single action. Cleanup leaves no fixture process or workspace.

### Negative / recovery cases

- Confirm a missing model ID, invalid server address or missing Harness executable cannot produce a green live result. Correct the environment and rerun under a fresh record.

### Pass criteria

- Both named tests run and the selected real model completes the allow and deny paths with exact local file evidence.

### Fail criteria

- Zero tests run, an unapproved file appears, a replay invokes the tool, the provider never sees the tool outcome, or the simulation is reported as an external Telegram account test.

### Blocked criteria

- No suitable Harness executable or authorized local tool-capable model is available.

### Evidence

- Build revisions, isolated endpoint class, model ID, sanitized test outcomes, test counts, tool-result request counts and exact byte comparison.

### Cleanup

- Confirm the local poller, fixture server and subprocesses are stopped. Remove test environment overrides. Leave the shared model server running.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-NATIVE-05: Manage reviewed native file tasks from normal settings

**User job:** Enable individually reviewed native file operations after first use, decide each request, and return to chat-only access without losing the existing conversation.

**Products:** Agent Messaging, Harness

**Role:** Enrolled Workspace owner and independent reviewer of disposable file operations.

**Human gate:** true (the owner reviews the destination, file access and each exact permitted operation).

**Automation class:** browser

**Severity:** P0

**Variants:** linux, macos

### Preconditions / fixtures

- Use the exact target builds on the selected supported OS, a completed owner-enrolled direct Workspace with an existing chat-only generated native Harness profile, its original transcript, an explicitly approved local model endpoint and private synthetic files. Keep a separate integration-key session and anonymous browser. Record the model and build identities, original profile, file digests and independent model/tool counters.
- Allow only the dedicated disposable files directory. Prepare a marker file, an absent output file, an editable file and an untouched control. Use the current `tests/fixtures/browser-native-harness-approvals.mjs` generated-profile lane as applicable; a scripted ACP fixture can test refusals but does not establish a real-model result.

### Steps

1. Sign in as owner in the ordinary chat and open **Configuration → Model and endpoint → Correct model or API key**. Inspect the current task access and cancel a draft change.
2. Select **Longer tasks with file review**. Attempt to save without the explicit file-review confirmation; switch away and back and inspect the confirmation. Submit unsupported tool or mode fields and an integration-key or anonymous save as separate negative controls.
3. Confirm the reviewed-file choice and the replacement/restart acknowledgement, then save. Inspect the staged profile, original chat and request counter; restart and explicitly start a new model chat.
4. In Plan, request a read of the marker and inspect the complete preview before approving once. In Build, deny a proposed write and cancel a separate pending write, then review and approve one exact write, one single edit and a two-fragment edit on the disposable files.
5. Verify the actual file bytes and independent tool records after each decision. Retry an already consumed decision and inspect the untouched control. Verify unavailable shell, plugin and MCP operations are not granted by this generated profile.
6. Return to ordinary Configuration and stage a **Chat only** replacement, acknowledging the restart and new-chat boundary. Restart, start a new chat and inspect its effective tools and retained old conversation.

### Expected results

1. The owner can reach task access without repeating onboarding; the existing profile is chat-only and cancel changes neither the saved profile nor transcript.
2. Reviewed-file access cannot be saved without its explicit confirmation; changing the selection clears the confirmation. Unsupported fields or modes and unauthorized sessions cannot grant tools or alter the manifest.
3. The new generated profile is bound to the approved endpoint and dedicated directory, lists only `read_file`, `write_file`, `edit_file` and `edit_files` with ask decisions, and enables supported steering. Its current limits are one hour per turn, 64 model turns, 96 tool calls, 400,000 reported session tokens, 32,768 context bytes, a 16,384-byte automatic checkpoint threshold and 4,096 summary output tokens; missing usage can stop further admission. Saving contacts no model. The original chat remains bound to its prior profile and history; the staged change needs restart and an explicit new chat.
4. Plan permits the individually approved read but does not perform a write. The denial and cancelled pending request cause no write. Each supported approved operation presents its complete bounded target and arguments or exact edit preview and needs its own decision.
5. Readback and attempt records agree: only each explicitly approved operation affects its intended file; denial, cancellation, replay and the untouched control cause no change. Batch edits replace files individually with local recovery; they are not assumed atomic. The profile does not grant shell commands, plugins, MCP or linked profiles, and ordinary generated file review does not enable general approval for unrelated clients or operations.
6. The replacement starts a new chat with no file tools; no extra file authority carries over. The previous conversation and profile history remain available under their original binding, and no old decision authorizes a new operation.

### Negative / recovery cases

- Refuse an incomplete, oversized or wrong-target preview and a changed or stale selection; retry only after a fresh exact review. Do not expand the workspace or grant extra tools to make a case pass.
- Generated native profiles target Linux and macOS. Record an unsupported platform or absent compatible Harness build as blocked; do not infer parity from another OS or an existing host-managed profile.

### Pass criteria

- Normal owner settings stage, apply and downgrade the reviewed profile with each exact operation independently decided and durable file effects verified.

### Fail criteria

- Unconfirmed or unauthorized access grants file tools, an incomplete preview is approved, a denied or cancelled operation changes files, a decision is reusable, or downgrade silently moves history or retains tools in the new chat.

### Blocked criteria

- The selected OS, owner session, compatible exact builds, approved real local model, controlled test directory or reviewer is unavailable.

### Evidence

- Build and OS identities, sanitized UI states and decisions, profile tool and limit summary, exact operation counts, before/after digests and conversation identifiers. Never retain keys, real file contents or private paths.

### Cleanup

- Stop only fixture processes, remove disposable profiles and files, and revoke synthetic credentials after retaining sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-NATIVE-06: Correct an active native turn from Workspace

**User job:** Send a scoped correction to an active native Harness turn without starting a second turn or authorizing a pending file request.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner, local fixture operator and independent reviewer.

**Human gate:** true (review any exact file request independently of the correction).

**Automation class:** browser

**Severity:** P1

**Variants:** linux, macos

### Preconditions / fixtures

- Use an enrolled direct Workspace and compatible native Harness profile that advertises steering, with an approved local model and private disposable state. Prepare a controlled relay or ACP fixture to hold a specific active turn and independent counters for requests, approvals and effects; record actual-model and fixture observations separately.
- Prepare two separate conversations, a bounded synthetic correction and a harmless file proposal held for review. Do not contact external providers or place real file data in the model input.

### Steps

1. Start one native turn and hold it at a controlled boundary. Verify the correction form or `/steer` entry is available only for the selected active supported turn.
2. Submit one correction and inspect the receipt, correction ID, active conversation and ordinary prompt counter. Verify the UI's reported state before the model resumes.
3. While an exact file proposal is pending, inspect its preview and queue a correction that changes the desired action. Deny the original proposal, then allow the active run to reach a later eligible boundary.
4. Compare the follow-up journal or controlled provider input and actual file effects. Check whether the correction was injected, remained undelivered or could not be confirmed, and compare that to the UI receipt.
5. Submit a blank, oversized or invalid correction and attempt one on a different, completed, cancelled or unsupported turn. Exercise a lost acknowledgement without automatically resending.
6. Restart or reopen the conversation and inspect the retained transcript and actual outcome. Repeat a bounded real-model turn on the selected OS and record its result separately from the controlled protocol fixture.

### Expected results

1. The control is tied to the selected active eligible Harness turn and is unavailable when the session is inactive, unsupported, cancelled or not safely readable.
2. An accepted correction reports **queued** with its ID and explicitly does not claim it was applied. It does not dispatch an extra ordinary prompt or modify another conversation.
3. A correction does not change or approve the already pending tool request. Denial keeps that operation from running; any later operation needs its own exact review.
4. A queued receipt is distinguished from later evidence of injection or nondelivery. Actual effects and follow-up state match the independently observed run; no reply or UI receipt alone proves application.
5. Invalid, stale, cross-conversation and unsupported submissions do not enter another run. An unconfirmed response is shown honestly and is not retried automatically.
6. The same history and documented outcome remain visible without inventing a correction after restart. The real-model turn and deterministic timing controls have separate evidence.

### Negative / recovery cases

- Check the 8 KiB UTF-8 limit and unsupported control characters. If the turn settles before confirmation, inspect the current turn and journal before deciding whether to submit a new instruction.

### Pass criteria

- Scope, queued-versus-applied distinction, pending approval boundary, invalid controls and actual outcome are independently verified.

### Fail criteria

- A correction reaches the wrong turn, queued is represented as applied, an existing request is silently approved or changed, or an unconfirmed correction is automatically replayed.

### Blocked criteria

- The selected OS, exact compatible builds, supported steering capability, isolated held turn, real local model or required reviewer is unavailable.

### Evidence

- Build, OS and model identity, redacted turn and correction IDs, UI receipt, follow-up observation, request counters and file digests; no raw correction, private path or credential.

### Cleanup

- Stop only the test turns and relay, revoke disposable access and remove their isolated state after evidence is saved.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-SETTINGS-04: Review native provider and directory boundaries after first use

**User job:** Change an eligible native provider choice or agent directory from ordinary settings without silently rebinding an existing conversation.

**Products:** Agent Messaging, Harness

**Role:** Enrolled owner, host fixture operator and independent reviewer.

**Human gate:** true (review the exact host-approved endpoint and directory before applying).

**Automation class:** browser

**Severity:** P1

**Variants:** generated, host-managed

### Preconditions / fixtures

- Prepare separate generated and host-managed native profiles, an existing completed chat and distinct host-approved local model destinations and directory choices where supported. Record identities, original bindings, request counters, an unavailable directory and a second browser with an older revision. No arbitrary host path or external provider is needed.
- For `generated`, use the reviewed replacement flow pinned to its approved endpoint. For `host-managed`, enroll distinct reviewed presets and directory labels through the documented host configuration. Where the generated profile has a host-managed directory, use a separate eligible directory fixture for steps 3–5 and identify it separately; do not assume both forms expose the same editor.

### Steps

1. Sign in after onboarding, open **Configuration → Model and endpoint** and inspect the selected model, destination, available choice and existing chat binding.
2. For the selected profile variant, cancel a model/preset edit, then choose a different eligible reviewed model or host-approved preset and save through its native flow. Inspect the original chat and provider request counters before restart.
3. Open **Agent directory**, select a different approved label and review its detected type and confirmation when required. Cancel once, then save the supported choice.
4. Attempt an arbitrary or unavailable directory, stale revision, changed host approval and integration-key model-credential action as independent negative controls.
5. Restart and explicitly open a new chat. Send one synthetic prompt and inspect the actual endpoint/model and working directory using independent fixture markers.
6. Reopen the original chat and inspect its recorded binding and transcript. Restore the original reviewed selection if a new conversation cannot resume the prior binding.

### Expected results

1. Normal settings distinguish the generated pinned profile from a host-managed preset list and expose only the eligible choices.
2. Cancel causes no change. Save stages only an approved choice and does not contact a provider. An existing conversation remains attached to its original profile or endpoint; generated profiles cannot silently select an unreviewed endpoint.
3. The chosen directory must be host-approved; an unconfirmed detected type needs explicit confirmation. Saving reports restart requirements without browsing arbitrary filesystem paths or relocating old transcripts.
4. Invalid, unavailable, stale or no-longer-approved choices and unauthorized credential actions do not mutate the saved configuration or broaden authority.
5. The new chat uses the reviewed endpoint/model and directory only when the selected build supports that combination; an actual response and backend working-directory marker, not the saved badge, establish it.
6. Original history remains intact and bound to its prior configuration; a mismatch is surfaced with recovery or a new chat rather than silently rebinding the old session.

### Negative / recovery cases

- Remove an approved fixture directory after staging and verify the documented refusal or recovery rather than granting a replacement path. Restore only the disposable original configuration.
- For a generated profile whose directory is host-managed, record that restriction and test a separate eligible directory choice rather than assuming a browser can change it.

### Pass criteria

- The actual variant's permitted provider and directory controls preserve approval, revision and existing-session boundaries across restart.

### Fail criteria

- The browser writes an unapproved destination or arbitrary path, stale state overwrites a newer save, a private credential is returned, or an old chat is silently rebound.

### Blocked criteria

- A variant lacks the supported editor, approved presets or directory choices, compatible model, owner session or independent fixture marker. An advertised missing control is a target failure.

### Evidence

- Profile/build identities, sanitized configuration and revision outcomes, masked UI captures, request counts and old/new binding digests; no keys, real addresses or private paths.

### Cleanup

- Restore only the disposable baseline, stop fixture services and remove temporary sessions, credentials and directories.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
