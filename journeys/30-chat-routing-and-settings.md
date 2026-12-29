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
| Telegram | Public chat name, public message link, private channel message link under `t.me/c/` and numeric ID | Numeric `allowedChats` ID, preserving its sign | A private join code cannot be resolved by the Bot API |
| Slack | Saved workspace channel and message URLs and canonical channel ID | `allowedChannels` ID from that workspace | A workspace join link has no channel, and a different workspace cannot supply one |
| Discord | Channel link, thread link, provider-confirmed guild invite with one accessible message channel | Exact `allowedChannels` ID for that channel or thread | Guild-only, unsupported or inaccessible channel invitations |
| Matrix | Room ID, `matrix.to`, Element, `matrix:` link and alias on the configured homeserver | Stable `allowedRooms` ID from the selected server | Unresolved alias or invalid room reference |
| Mattermost | Channel URL and post permalink from the configured server | Channel ID in `allowedChannels` | A team invitation or link on another server |
| WhatsApp | Phone link from `wa.me`, chat address and group invitation with a running linked device | Canonical chat address in `allowedChats` | A group invite without its matching linked device |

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

- Prepare the valid references, canonical room A and control for the selected provider from the table. Save only fixture connection details. Keep the connector disabled except where a running device is required.
- Use a sandboxed browser on the direct loopback Workspace. Instrument provider reads, membership changes, outbound posts and configuration writes.

### Steps

1. Open a normal chat and follow **Chat options → Manage chat apps**. Configure the selected app and enter the canonical room ID. Choose **Resolve chat**.
2. Resolve each valid link in the table separately. For an alias or invitation, inspect the fixture lookup and the selected account.
3. Cancel the first selection. Resolve again, add A to the draft, resolve the same room a second way and review the list.
4. Save the scoped connector settings. Reload Configuration and read the stopped manifest privately.
5. Run `soulsteads-messaging workspace configure resolve-chat APP --json` on the same authorized host, supplying the link on private stdin. Compare with the saved selection.
6. Restart with the saved volume and reopen the same connector from the regular Configuration screen.

### Expected results

1. The picker shows the matching ID for this app. The saved room list, membership and prompt count have not changed.
2. Each supported reference yields exactly the intended ID. Provider lookups use the saved connection. Directly encoded IDs require no external service.
3. Cancel leaves the draft unchanged. Adding the same room never leaves duplicate effective permissions or adds room B.
4. The expected provider field contains the canonical selection. No invitation text, URL or additional room persists. The saved sender list and enabled state are unchanged.
5. The output names the same field and ID. Resolution alone never mutates the configuration or sends a message.
6. The reviewed room and account are still selected. The setup wizard has not reopened.

### Negative / recovery cases

- Resolve the control reference and a malformed link. The picker explains why the room is unknown without retaining the link. Existing room A stays intact.
- Simulate an unavailable lookup, restore the fixture and retry once. Only the successful response can be added.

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

- Use synthetic bot and member identifiers, group A, group B, a thread, a direct conversation and both authorized and unauthorized senders. Enable the fixture events needed to observe unmentioned messages.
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
