---
type: "Test Journey"
title: "Scoped native chat controls and recoverable Harness work"
description: "Qualify linked chat controls, native owner settings, exact-project work inventory, mixed file edits, ACP questions and detached suite recovery."
tags: ["soulsteads", "test-plan", "journeys", "scoped-chat-and-harness-work"]
timestamp: "2026-12-29T08:20:00Z"
x-soulsteads-path: "journeys/37-scoped-chat-and-harness-work.md"
---

# Scoped native chat controls and recoverable Harness work

Use isolated accounts, processes, homes, workspaces and volumes. Record the exact builds and selected variant. Browser persistence, synthetic provider delivery, real local inference and a running container are separate observations. An older result or a passed prerequisite is evidence only for its observed behavior and build. Complete a scoped [run record](../docs/24-recording-a-run.md) before marking any case or variant.

### Retained observations

| Observation | Recorded evidence and scope |
| --- | --- |
| Slack thread routing | `connector-slack-shortcuts.log` recorded 58 passing Connector tests and one ignored test. `msg-slack-all.log` recorded 11 passing Messaging replay cases, including exact thread binding, non-forwarding of unsupported actions and requester-owned cancellation. These are synthetic provider events. |
| Mattermost legacy and aliases | `chat-menu-rerun.mfL8dPJi/mattermost-native.log` recorded seven passing callback tests before the alias change. `journey37-mattermost-native.log` recorded seven passing tests from the built alias-enabled suite, including individually bound tokens, argument refusal, exact thread controls and the original registrations. Both used synthetic callbacks. |
| Normal owner settings | `journey37-browser-discord-bindings.log` recorded a passing Chromium fixture. The owner saved exact Discord bindings and enabled Slack's native-menu setting. Existing allowed channels were retained and integration-key edits were forbidden. The log pins both binary digests. The browser fixture used local synthetic services. |
| Slack and Discord model choices with inference | `chat-menu-rerun.mfL8dPJi/slack-live-approval.log` and `discord-live-approval-traced.log` each recorded a passing qwen38 Harness test through a synthetic provider. Both applied model choices and separately allowed and denied reads. The Slack run also observed the original prompt and tool result after a backend switch. |
| Native Harness | `harness-38e2624-full.log` contains the full native regression run, including project work, mixed edit and ACP question fixtures. Separate live qwen38 ACP captures in `ss-reviewed-create-u4f9k2ei` and `ss-acp-question-live-_5posh7r` show the mixed review with undo and redo, and the numbered form with a separate denied write. |
| Workspace questions | `q-real-2-qwen38.log` recorded a passing real browser flow with numbered choice and decline, separate owner approvals and denials, cancellation, batch creation and resumed native session. The earlier `live-questions-qwen38.log` ended with a timeout during the question flow. Preserve the distinction between those runs. |
| Suite background and work | `suite-work-live.MgiOPjwH/qualification.log` recorded Docker with a local qwen38 route, exact approved bytes, denial, delivered correction, held-write cancellation, one exact numbered answer and Router-free inspection of interrupted work. This log covers those observations on that image and volume. An independent backup restore or rootless Podman lane needs its own record. |

## CHAT-SLACK-01: Open the exact Slack thread from a linked slash command or shortcut

**User job:** Use a private native menu to inspect or control the intended Slack thread.

**Products:** Agent Messaging, Chat Connector, Harness

**Role:** Socket Mode fixture operator and independent session reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** linked-slash, message-shortcut

### Preconditions / fixtures

- Use an isolated verified Socket Mode app fixture with the `commands` scope, Interactivity, an explicitly allowlisted `C` channel, and thread isolation on. Enable Slack private thread menus. Use two threads in the same channel with distinct active session IDs, a sibling channel, an allowed requester, a second member and a denied member.
- Provide an instrumented adapter with setting readback, supported and unsupported actions, one held turn and separate request and effect counts. Record Socket Mode acknowledgements and each outbound method in order. Let the configured Slack Web API fixture delay or change its `chat.getPermalink` response. Count any access to a pasted link or supplied response URL separately.

### Steps

1. Generate the Slack definitions with `python3 scripts/native_chat_commands.py slack` in Messaging. Verify the selected entries exist in the synthetic app registration and connect to the verified Socket Mode fixture.
2. For the linked-slash variant, issue `/messaging_status`, `/messaging_models` and `/messaging_model` with a same-channel permalink to a reply in thread A. For the shortcut variant, choose **Status**, **Model**, **Reasoning**, **Mode** and **Session** on an actual reply in thread A. Put a different thread or identifier in that reply’s body.
3. From the selected private menu open one advertised setting, apply a choice, and reopen the matching readout in A and B. Replay the action and try the same menu as the other member.
4. In the linked-slash variant try `/messaging_usage`, `/messaging_compact` and `/messaging_cancel` against A with its exact link. In the shortcut variant use **Session** for the advertised controls. Hold the requester’s turn, attempt cancellation as the other member, and then request cancellation as the owning member.
5. Repeat with missing and malformed links, a different workspace or channel link, conflicting shortcut coordinates, an empty thread, a missing capability, and a replayed Socket Mode envelope. Try `/messaging_help` without a link, then send one ordinary addressed message.
6. For a linked command, hold the canonical lookup for a reply in A, then return the matching permalink. Repeat with B’s root in the same channel, a different reply, a failed lookup and a pasted link that claims B’s root for A’s reply. For a shortcut, disable the lookup endpoint and open the controls on A’s reply.

### Expected results

1. The definitions include optional private commands and five message shortcuts. Generation makes no network calls and includes no credential. Startup recognizes the exact synthetic installation before accepting private actions.
2. The permalink or selected message resolves to A’s thread root, including for a reply. The menu and results stay private. The message body cannot supply a target or become a prompt. Opening controls does not send inference or create a new session.
3. The accepted setting is applied once to A and confirmed by its backend. B keeps its own selection and session. A different requester or replay cannot reuse the action.
4. Usage reads A’s advertised data without model inference. Compaction runs only when offered and only after one deliberate action. Cancellation targets only the owner’s held turn. Any acknowledgement is a stop request until the fixture confirms settlement.
5. Invalid, unauthorized, empty and unsupported controls cause zero inappropriate backend operations and never fall back to a recent thread. The read-only help works without a thread, and the subsequent addressed message follows ordinary delivery.
6. Socket Mode acknowledges first. Linked commands use the verified installation’s `chat.getPermalink` with the channel and reply timestamp. No action runs while waiting. Only a matching workspace, channel, message and root can reach A. A failed or mismatched lookup sends a private error without a thread ID and changes neither session. The shortcut uses the verified message directly with zero permalink lookups.

### Negative / recovery cases

- For a legacy help-only registration, verify private help still works and unregistered controls do not masquerade as provider commands. Include an unverified app, a disabled native option, and an excluded DM or externally shared channel.
- Verify that neither the pasted URL nor the response URL receives a request. Denied actors and malformed commands must trigger zero canonical lookups. If a state change is unconfirmed, inspect A before trying a fresh control.

### Pass criteria

- The exact provider envelope and origin select A, each scoped action agrees with independent counts, and ordinary messages still work.

### Fail criteria

- Thread or member identity is inferred, a link is fetched, a control leaks a private result, or a replay changes settings or triggers a second action.

### Blocked criteria

- The selected entry point, verified app, two active thread scopes, held turn or independently observed adapter is unavailable.

### Evidence

- Exact Agent Messaging, Chat Connector and Harness revisions, selected variant, synthetic envelope and action names, masked actor/thread/session IDs, acknowledgement order, API method counts, private error destination, target resolution and readback counts. Provider replay evidence applies to the synthetic transport.

### Cleanup

- Release or cancel the synthetic held turn and remove the disposable app, peer, session state and temporary definitions.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## CHAT-MM-01: Preserve legacy Mattermost controls alongside optional aliases

**User job:** Operate a bound Mattermost thread with the original registrations or add direct aliases without widening access.

**Products:** Agent Messaging, Chat Connector, Harness

**Role:** Private callback fixture operator and independent requester reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** legacy, aliases

### Preconditions / fixtures

- Run the private POST callbacks against a synthetic Mattermost server and scoped proxy. Seed separate opaque fixtures for bot token, proxy key, two original registration tokens, and a distinct token for each enabled alias. Use two teams or thread roots, an authorized requester and another allowed user.
- Prepare one active session with model, effort, mode, usage, compaction and cancellation controls as applicable, one empty thread, one held turn and a pending file review. Observe session and action counters without recording credential values.

### Steps

1. Generate the baseline Mattermost definitions, then generate optional definitions with `python3 scripts/native_chat_commands.py mattermost --aliases`. Configure just the original registrations for the legacy variant, or those registrations plus all selected aliases for the aliases variant.
2. From a permitted thread invoke `/messaging_help`, `/messaging_help live`, `/messaging_model`, and the documented `/messaging_model` arguments for status, models, effort, mode and approval. Compare with the direct aliases when enabled.
3. Exercise usage and compact with the legacy arguments or `/messaging_usage` and `/messaging_compact` in the alias lane. Open a held turn and request cancellation through the selected lane as the wrong actor and then as the active requester.
4. Try an unregistered alias, an optional alias with arguments or the wrong registration token, duplicate token configuration, a spoofed team or channel, a mismatched thread, a missing proxy key and a replayed callback. Check actions for wrong requester and nonce.
5. Restart the isolated service with aliases omitted and use the original two registrations again. In a disposable variant where a callback outcome is uncertain, read current settings and operation counts before retrying.

### Expected results

1. Baseline definitions retain `messaging_help` and `messaging_model`. The opt-in definitions are argument-free and keep independent token fields. Definition generation makes no requests. Legacy startup requires no alias tokens.
2. Responses are private and correspond to the original team, channel, thread and requester. Alias controls and the original command route execute equivalent supported actions, including the one-use review. Opening a menu does not start inference.
3. Each supported action reaches the exact attached session. Usage is read-only, compaction counts once, and a request to cancel another user’s turn does not take effect. The requester receives an acknowledgement tied to the held turn, not a claim about undoing earlier effects.
4. Invalid and stale requests do not forward an action or use a response URL. A bad or colliding registration is refused without weakening the other token, proxy, membership and scope checks. Previously opened actions are single-use.
5. The original registrations still work after removal and restart with earlier saved conversation state. The uncertain outcome is identified from readback or remains unconfirmed, without automatic replay.

### Negative / recovery cases

- Exercise teamless direct messages, unknown/forged thread roots, answer replay, and missing advertised capabilities with the unchanged proxy source rules. Keep official-server qualification separate from webhook replay.

### Pass criteria

- Legacy controls and the selected optional alias lane preserve private scope, distinct registration authentication and exact action counts.

### Fail criteria

- An alias changes authorization, a legacy installation stops working, one token authorizes another trigger, or wrong-scope/replayed inputs call a backend.

### Blocked criteria

- The private proxy, original registrations, selected alias registrations or isolated Mattermost session fixtures are unavailable.

### Evidence

- Exact builds, selected lane, sanitized registration names, private response types, rejection reasons, matched session/approval IDs and backend counts. No token values, response URLs or prompt bodies.

### Cleanup

- Settle held fixture work before stopping the proxy, then remove only fixture registrations, tokens and state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-DISCORD-01: Import Discord native command bindings from ordinary owner settings

**User job:** Configure the exact Discord application, guild and command IDs from an already enrolled Workspace.

**Products:** Agent Messaging, Chat Connector

**Role:** Enrolled Workspace owner and independent access reviewer.

**Human gate:** false

**Automation class:** browser

**Severity:** P1

**Variants:** local

### Preconditions / fixtures

- Use a disposable Messaging service with configuration writes enabled, an enrolled owner, a separate legacy access-key context, an existing Discord connector, an exact channel/thread allowlist and two browser tabs. Prepare a synthetic Discord gateway and valid, duplicate, mismatched and malformed binding imports.
- Record current config digest, connector revision, private channel policy and restart status. Preserve an unrelated connector in the same fixture so changes can be compared.

### Steps

1. Run `node tests/fixtures/browser-discord-bindings.mjs MESSAGING_BINARY ACP_FIXTURE` from the Messaging checkout with the documented Chromium and Playwright setup. Independently enter ordinary **Configuration → Configure Discord → Advanced** as the owner without re-enrollment.
2. Import the reviewed Discord bindings for one application and guild. Inspect the preview and save in the ordinary connector panel. Read back the selected IDs and the unchanged allowed channels and unrelated connector.
3. Attempt a malformed or ambiguous import, duplicate IDs, mismatched application or guild fields, and a save from a stale tab. Independently attempt the change through the legacy access-key context.
4. Restart the disposable service as required for connector configuration. Send one provisioned synthetic interaction with exact application/guild/command/channel IDs. Repeat with a different ID and with an excluded physical thread.
5. Check the saved state after reinstalling the disposable fixture or reopening the settings, and verify the normal addressed text path still works.

### Expected results

1. The fixture completes through the normal owner browser, and the binding import is an ordinary advanced connector setting. A separate legacy session does not obtain owner privileges.
2. The valid import changes only the reviewed binding fields. The channel allowlist, other backend settings and credentials stay unchanged. Saving does not register commands with Discord or start inference.
3. Invalid imports and stale or unauthorized saves are rejected without a partial binding update. The legacy write is forbidden and the approved config digest remains current.
4. Only the exact permitted synthetic registration reaches its native action. A wrong guild, application, command or disallowed physical thread cannot open a picker or mutate a session. This establishes replay behavior separately from browser persistence.
5. The saved binding survives restart and remains editable in ordinary settings. The text-control path remains available with its original access policy.

### Negative / recovery cases

- A thread ID must match its physical channel binding. A parent channel cannot substitute. Test a different owner revision and an unregistered or global command against the synthetic gateway.

### Pass criteria

- Ordinary owner settings persist only the reviewed binding, enforce authorization and render a usable native action from an exact synthetic registration.

### Fail criteria

- Import partially changes the wrong connector or allowlist, an unauthorized or stale user saves, or an exact scope check is missing.

### Blocked criteria

- The owner fixture, editable connector panel, Chromium, opted-in route or synthetic gateway is absent.

### Evidence

- Browser build, fixture revision, masked before/after fields and code/state outcomes, restart observation, provider replay counters and unchanged private grant fields.

### Cleanup

- Close both browser contexts and remove the isolated workspaces, mock gateway state and local binding file.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-SLACK-01: Enable Slack native model menus through normal Workspace settings

**User job:** Turn on private Slack menus from existing settings and verify that a native choice governs the intended conversation.

**Products:** Agent Messaging, Chat Connector, Harness

**Role:** Enrolled owner, scoped fixture requester and independent reviewer.

**Human gate:** true (approve the exact disposable local model route before inference).

**Automation class:** browser

**Severity:** P1

**Variants:** qwen38

### Preconditions / fixtures

- Use an enrolled owner, synthetic Slack Socket Mode app, verified installation, explicit `C` channel allowlist, isolated threads, and one inactive scope. Approve one loopback local tool-capable model endpoint and an exact Harness binary. Record served model, configured choices and invocation budget.
- Use real Chromium for settings and an instrumented synthetic Slack API for wire and inference. Prepare an addressed fallback path, one fixture file allowed for read and one separate denied read. Keep a stale browser and a legacy access-key context.

### Steps

1. Open ordinary **Configuration → Configure Slack → Advanced**, read the current state of **Private thread menus and commands**, enable it, save and reopen settings. Attempt the same update from the stale or legacy context.
2. Restart the service and compare the reviewed `slack.nativeModels` field and exact thread-isolation/channel settings with the pre-save state. In a permitted active thread open the native model picker and compare its options with the live Harness session advertisement.
3. Choose one allowed model, read the selection back privately and run one harmless fixture turn that requests the expected read and a separate denied operation. Capture provider and approval counts and confirm the sibling thread remains on its prior model. Repeat the authorized local fixture through `cargo test --locked --test wire_api_replay --test discord_native_model native_harness -- --ignored --nocapture` in Messaging to record the two synthetic transports separately.
4. Switch through an approved stand-in backend and back in a disposable thread. Check same-session readback, one original transcript marker and one approved tool-result marker at the real model request boundary.
5. Disable the option through the same owner panel and restart. Verify old controls cannot mutate a session, an empty thread cannot start one, and the addressed text fallback still obeys access rules.

### Expected results

1. The owner can change the native option after enrollment without replacing the connector. Stale or legacy changes cannot overwrite the saved setting and the browser response identifies the result.
2. The exact opt-in persists across restart with original channel and isolation settings intact. Only a verified installation in a permitted active thread shows the private advertised choices. Opening the picker causes zero model calls.
3. The selected model is confirmed for the original session. The real approved local model receives the subsequent fixture turn and one allowed read result, while the denied operation stays denied. The other conversation’s binding and settings remain unchanged. The separate Discord run reports its own binding, approvals and provider evidence.
4. The restored Harness binding uses its original session and the expected prior evidence appears in the new model request. A backend switch is recorded separately from a model choice, and no old mutation is replayed.
5. Disabling removes native menus from the eligible fixture. Old, unverified, empty and unsupported scopes cannot apply a setting. The addressed text fallback still functions for its permitted scope.

### Negative / recovery cases

- Record browser enrollment and PATCH, synthetic Slack delivery and live local inference as separate observations. An unavailable model blocks the inference steps even if the UI and wire fixtures pass.

### Pass criteria

- Ordinary settings save and enforce access, verified native controls keep exact scope, and the reported model choice is confirmed by the authorized real local turn.

### Fail criteria

- A browser save registers provider commands, a native menu targets an inactive or different thread, a selection is presented as successful without backend evidence, or a separate approval is bypassed.

### Blocked criteria

- The approved model route, owner browser, real Harness binary, verified synthetic app or exact request counters are missing.

### Evidence

- Browser setting readback, connector and Harness builds, model ID and private route approval reference, masked scope and action counts, recorded setting confirmation and prior-session markers. Slack transport remains synthetic.

### Cleanup

- Close the owner contexts and stop only the disposable Messaging, Slack fixture and local test adapter. Remove private test config and state after preserving sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-WORK-01: Inspect exact-project Harness work without starting an engine

**User job:** Find current, waiting or interrupted work and the supported inspection command.

**Products:** Harness

**Role:** Local Harness operator and independent journal reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P1

**Variants:** local

### Preconditions / fixtures

- Seed one Harness agent and private home with two distinct recorded projects, including a nested project. Prepare active detached runs, held approval and question attempts, a waiting goal, an interrupted run, stale or dead receipts, a torn journal tail, and an already completed run.
- Use synthetic fixture content and an independently counted provider. Hold active work at repeatable boundaries and freeze bytes or use a quiet boundary for comparisons. Keep one credentialless profile and one empty home.

### Steps

1. Run `soulsteads-harness work` and `soulsteads-harness work --json` with the intended profile and home. Compare all rows with the exact-project journals and worker leases.
2. Inspect genuine waiting input and approval through each row’s `next_action`. Inspect a stopped or stale receipt and the waiting goal with the suggested read-only command. Compare with the underlying receipts and journal evidence.
3. Run `work --workspace PATH --limit 1 --json` for the nested project, and then run without the override. Test invalid limits and inspect a bounded scan or unavailable journal record.
4. Repeat while a stopped worker’s journal is independently available and after a newer run supersedes an older receipt. Observe the torn-tail bytes and the effect of a live writer on certainty.
5. Point the credentialless profile at the populated fixture, then inspect the missing home. Compare provider count, file hashes and directory creation before and after each inspection.

### Expected results

1. The default report is scoped to the selected agent, home and exact project. JSON is versioned and includes fixed status, evidence, identifiers and next action. It omits private labels, prompts, paths, contents and credentials and excludes completed and unrelated work.
2. Verified live waits have matching journal and worker evidence. Read-only actions identify the intended session, pending review or question without deciding it. Stopped and stale receipts are distinguished from journal-only evidence and supply inspection instead of resumption.
3. Only the exact selected project is visible. Output respects the accepted row bound and reports `limited: true` for incomplete coverage. Invalid bounds are refused without work.
4. An unrelated lease or stale receipt cannot claim a live prompt. A newer run owns the current association. An incomplete journal is surfaced for inspection and its existing bytes stay intact.
5. Reports require no provider calls or credentials. Inspection does not write to recorded state, trigger resume or create the missing home.

### Negative / recovery cases

- Include a same-agent foreign project and a copied or mismatched task receipt. Use a fixture marker in private input, review and raw journal text and verify it is absent from both report formats.

### Pass criteria

- Exact scope, redaction, evidence categories, bounded coverage and read-only suggestions agree with independent fixture observations.

### Fail criteria

- A foreign or terminal task leaks into the report, private details appear, stale state is reported as live without evidence, or inspection dispatches or writes work.

### Blocked criteria

- The project identities, held controls, journal fixture or provider/side-effect counter are unavailable.

### Evidence

- Harness revision, scope and ID digests, both report forms with fixture details redacted, observation statuses, provider count and before/after bytes.

### Cleanup

- Release held requests through their own authorized controls, stop the fixture peer and remove disposable homes.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-WORK-01: Inspect suite background work with the Router and services stopped

**User job:** Recover the visible state of suite-managed work from a saved volume.

**Products:** Soulsteads Suite, Harness, Model Router

**Role:** Isolated container operator and independent volume reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P1

**Variants:** docker, podman

### Preconditions / fixtures

- Use the exact suite image and Harness pin on one dedicated engine. Seed a private data volume with `/data/background/workspace` and Harness state from both suite profiles. Hold or seed valid living and stopped receipts plus foreign project or unrelated Messaging/ACP journals.
- Prepare an instrumented approved fixture route that can be unavailable and an independent volume snapshot. Select a separate Compose project or equivalent named container and record engine, image and volume identities.

### Steps

1. While the isolated suite is running, invoke `soulsteads-suite work` through a new exec process and `soulsteads-suite work --limit 1 --json`. Compare the candidate tasks and suggested actions against both background profiles.
2. Try an unrelated project, a foreign session, an invalid limit, and a supplied `--workspace` override. Inspect an absent or untrusted background path using a separate test volume.
3. Stop the Router and verify the report on the same state. Stop the fixture suite, then run `docker compose run --rm --no-deps suite work --json` on the same Compose project or an equivalent one-shot rootless Podman run using the same disposable volume.
4. Run the suggested inspection controls in the relevant authorized fixture context, and compare profiles, receipts, session bytes, output and Router request counts before and after.

### Expected results

1. The wrapper includes valid tasks from both same-workspace profiles with ordinary redaction. The bound is applied and any truncated report records limited coverage.
2. The suite keeps its fixed background workspace. Foreign and unrelated journals stay outside the view, invalid options are refused, and missing or unsafe paths fail without repairing or provisioning the volume.
3. The report reads local saved state and does not require credentials, Router replies or startup of dependency services. A stopped or unresolved task is described conservatively. No hidden replacement job starts.
4. Inspection commands refer to the correct task/session and leave saved records and original profiles unchanged. No model or approval action occurs during inventory.

### Negative / recovery cases

- Use an entirely empty volume and a symlinked background path. An unsupported engine or a Docker route failure cannot qualify the Podman evidence.

### Pass criteria

- The selected engine reports the correct fixed-workspace state before and after stop with no Router requests, writes to saved state or private details in the inventory.

### Fail criteria

- Read-only inventory starts services or mutates saved state, accepts a path escape, includes another project, or suggests automatic replay.

### Blocked criteria

- The exact image, selected engine, correct initialized volume, or isolated snapshots are unavailable. Synthetic wrapper tests alone do not qualify a container run.

### Evidence

- Image digest, selected engine, suite and Harness revisions, volume/scope identity, redacted reports and safe actions, and unchanged snapshots and peer counters.

### Cleanup

- Remove only the one-shot container, test Compose project or named container, and disposable cloned volume.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-EDIT-01: Approve one mixed file batch and review its inverse before undo and redo

**User job:** Create an absent UTF-8 file while replacing text in an existing file, then safely undo or reapply the confirmed batch.

**Products:** Harness, ACP

**Role:** Workspace user, operator approving each diff and independent file reviewer.

**Human gate:** true (review exact fixture bytes and each inverse before applying them).

**Automation class:** cli

**Severity:** P0

**Variants:** qwen38

### Preconditions / fixtures

- Use private Harness state outside a disposable project with a separate existing parent directory and fixture files. Grant `edit_files` only where intended. Prepare a mixed request with exact old/new text and `{path,create:true,new_string}` containing the whole new file, including an empty creation case.
- Use an approved qwen38 local ACP model for the real-model path and a fixed synthetic fixture for timing faults. Record mode and inode, controlled concurrent destination or replaced inode, and a later-operation failure to exercise partial outcomes.

### Steps

1. Run `workspace-edit preview --edits REQUEST` before creating the home. In a separate copy use a live ACP prompt to request the same mixed batch. Record complete preview contents, operation types, exact review request count and pre-approval filesystem state.
2. Confirm a valid mixed review once through the selected entry point. Read the manifest/outcome through `workspace-edit recover` and record installed bytes and permissions.
3. Preview `workspace-edit revert EDIT_ID`, confirm its exact inverse, inspect the new recovery ID and the preserved copy. Preview another revert of that ID and reapply when the target is absent.
4. Repeat the undo on a fresh batch after replacing the created inode with another file containing the same bytes. Separately occupy the target after a redo preview and retain the conflicting file.
5. Attempt a symlinked or missing parent, an already occupied target, duplicate creation and replacement for one path, and a concurrent creation. Force a later refusal after one successful file operation and inspect which files are eligible for reversal.
6. Remove the durable applied outcome on a disposable interrupted copy, inspect its recovery record, and attempt a revert. Compare journals, counters and exact bytes across all offline inspections.

### Expected results

1. A single review shows the exact replacement fragments and the entire creation, including explicit empty-file intent. No file, recovery state or workspace directory is created by preview or while ACP awaits permission.
2. The approved batch changes only eligible reviewed paths. The new regular file is mode 0600 and the report records confirmed outcomes and the batch ID. No existing destination is overwritten.
3. Undo reverses the existing text and moves the confirmed unchanged created inode to its recovery name. Redo shows a creation and restores exactly the reviewed bytes only into the absent destination.
4. A same-byte replacement inode does not authorize removal. An occupied redo destination blocks the stale inverse, preserving both the fixture’s other paths and the other writer’s file.
5. Unsafe or ambiguous requests are refused. At most one concurrent creation wins and no one overwrites the winner. Partial recovery names each applied, refused or unattempted file, and an inverse covers only confirmed applied work.
6. An unrecorded outcome remains uncertain and cannot be undone automatically. Inspection and offline reversal make no inference and do not rewrite the originating journal.

### Negative / recovery cases

- For a missing original created path, `--original` cannot present an empty file as a recovered original. A later attempt to reverse a changed or incomplete batch requires independent inspection.

### Pass criteria

- One mixed review authorizes exact scoped bytes, independent undo and redo work, stale and concurrent changes are preserved, and recovery identifies only proved outcomes.

### Fail criteria

- A creation overwrites an existing file, an unreviewed action runs, an unconfirmed outcome is replayed, or undo removes a different inode.

### Blocked criteria

- The exact Harness build, isolated workspace, disposable concurrency fixture, recoverable state or approved local ACP peer for the live path is missing.

### Evidence

- Exact build and model identities, request/approval counts, diff and staged operation shapes, before/after digests and mode/inode comparisons, recovery statuses, provider count and unchanged journal digests.

### Cleanup

- Recover or copy inspected displaced data before removing only disposable workspaces, review state and synthetic fixtures.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-ACP-QUEST-01: Negotiate a numbered ACP question without granting file permission

**User job:** Answer or dismiss one active question in a capable editor while retaining separate tool approvals.

**Products:** Harness, ACP

**Role:** Local ACP client operator and independent turn reviewer.

**Human gate:** true (approve the exact local model route and decide each separate tool permission).

**Automation class:** cli

**Severity:** P0

**Variants:** qwen38

### Preconditions / fixtures

- Use a trusted local stdio client that implements ACP v1 forms, a second non-supporting client, and an isolated profile with explicit `ask_operator`, `[acp] operator_questions = true`, protected private home and a separate write permission. Prepare a held-response fixture and an authorized qwen38 local model.
- Use independent one-field numbered response and approval observers. Seed two session scopes and enough model/tool budget to test the four-question bound. Keep a copy with operator opt-in disabled.

### Steps

1. Initialize with `clientCapabilities.elicitation.form = {}` and also with clients that omit forms or only advertise URL elicitation. Compare the negotiated Harness capability, offered model tool set and exact ordinary-session grants.
2. On Plan and after resume in Build, request a valid question. Inspect the standard `elicitation/create` frame, match its session and tool-call IDs to the active attempt, and select choice 2 using the same JSON-RPC request.
3. Have the real approved local model propose a file write based on the selected number. Confirm the content uses the selected label, then deny the separate `session/request_permission`. Compare file bytes, model requests and the journal outcome.
4. Decline a different question. Test extra fields, wrong types, noncanonical numbers, out-of-range choices, oversized labels, and more than four questions in one turn. Observe the provider-visible result and private counters.
5. Hold a form and cancel the session, then respond to the old request after starting a fresh turn or connect again without support. Independently use the form’s `cancel` action and inspect cancellation and subsequent requests.

### Expected results

1. Only the client negotiating forms with an enabled, explicitly granted eligible profile sees the capability and tool. Unsupported or opted-out clients can still attach with the same durable grants and receive no forms.
2. The standard form matches the active session/attempt and requires exactly one string `choice` in the offered numbered options. The answer delivered to the model contains the chosen number. Plan retains its write restrictions and Build retains the profile’s approval rules.
3. The model can use the choice in its next proposal, but the independent permission must decide the write. Denying it leaves the file unchanged and the question result is distinguishable from the tool approval.
4. Declining supplies no choice. Malformed inputs and over-budget questions deliver no answer or uncontrolled text. Up to four valid questions use the turn’s normal budget.
5. Cancellation retires the exact outbound request and stops the turn. Late answers do not reach a new turn or an unsupported session, and resumption does not change the recorded grants.

### Negative / recovery cases

- Test unsolicited responses, wrong JSON-RPC IDs, an unnegotiated or non-stdio transport, and an existing goal profile. When a form disconnects, verify no response or worker restart is fabricated.

### Pass criteria

- Numbered questions work on the intended local ACP connection, stale and malformed responses are rejected, mode/resume grants remain correct, and no answer authorizes a write.

### Fail criteria

- Questions leak to unsupported clients, answers cross turn scope, cancel permits later tool work, or a choice bypasses `session/request_permission`.

### Blocked criteria

- The exact Harness build, form-capable client, local model approval or held/deadline control is unavailable.

### Evidence

- Harness and local model identity, selected profile and scope digests, request kinds and attempt IDs, numbered choice and independent approval outcome, cancellation frames, provider counts and byte digests.

### Cleanup

- Close only the isolated ACP connections and release held fixture work before removing their private profiles and state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MSG-QUEST-01: Answer or decline a Workspace question independently of file review

**User job:** Use a real owner browser to answer a clarification or decline one while retaining control of each file operation.

**Products:** Agent Messaging, Harness, ACP

**Role:** Enrolled Workspace owner and independent browser and journal reviewer.

**Human gate:** true (review the native profile, exact local route and separate file decisions).

**Automation class:** browser

**Severity:** P0

**Variants:** qwen38

### Preconditions / fixtures

- Use exact native Messaging and Harness builds, an authorized local model route and isolated Workspace with an enrolled owner. Prepare generated **File review and follow-up questions**, default/read-only, and reviewed-without-questions profiles with dedicated conversations and a second stale or unauthorized browser context.
- Use independent request, question and approval counters, a held form and browser reload. Keep unrelated conversation and file fixtures for replay and isolation checks. Separate the deterministic browser/CAP fixtures from actual local model inference.

### Steps

1. Select **File review and follow-up questions** in normal native Harness setup, review/save it and start the intended new conversation. Compare the generated profile and retained earlier profile. In the Messaging checkout run `node tests/fixtures/browser-native-harness-approvals.mjs --live MESSAGING_BINARY HARNESS_BINARY APPROVED_BASE_URL qwen38 --generated --questions`.
2. Send a bounded fixture prompt that requests a numbered question. Before selecting, reload the owner browser and inspect the question panel. Attempt access from an unauthorized context and send an invalid decision to the question route.
3. Choose the second option and verify the owner result and backend response. Replay or cross-target the same choice against a different turn or conversation and check the independent counters.
4. Start a separate turn with a different question and choose **Decline to answer**. Verify the form clears and the model receives no selection. Exercise Stop or a retired form with a second context.
5. Ask for a separate exact file operation and verify the file review panel appears independently. Deny it and compare bytes. On a fresh action review and allow one harmless fixture change and independently check exact bytes.
6. Repeat under the two profiles that do not opt into questions and inspect a past conversation’s transcript after reconnect or restart.

### Expected results

1. Only the reviewed question-enabled profile adds `ask_operator` and ACP opt-in. Existing native sessions keep their original profile and the file tool approval policy is unchanged. Browser settings alone establish no model behavior.
2. The authenticated owner sees a bounded, numbered question in the question panel. Reload preserves the exact live prompt. Unauthenticated or malformed submissions do not consume it, expose it to another session or render a file permission action.
3. The exact active question accepts one choice. The next model request receives the numbered result and the resulting reply matches it. Replay and cross-scope submissions cause no additional backend answer.
4. Declining resolves only the question with no chosen value. Retirement or Stop removes the choice from the active surface and a stale client cannot revive it. No file decision is made by the decline.
5. The file approval is an independent confirmable operation with a distinct attempt and review. Denial leaves the file absent or unchanged. A fresh allowed operation changes only its reviewed fixture path.
6. Unsupported profiles do not negotiate or display questions. Old browser history remains available under the original session, while old question controls are inactive.

### Negative / recovery cases

- Use keyboard navigation or a short mobile viewport for the question panel and check focus while a separate approval is visible. Record disconnect, unconfirmed host state and displayed assistant output independently.

### Pass criteria

- A real owner browser and authorized local model complete select and decline, with independent file approval and refusal of stale or unauthorized actions.

### Fail criteria

- The question discloses another session’s content, a replay reaches the model, a selected or declined answer decides a file approval, or the UI claims an unobserved model outcome.

### Blocked criteria

- No exact question-capable Messaging/Harness pair, authorized local model, owner browser, generated profile or independent approval fixture is available. Rendering or protocol mocks alone leave the live case incomplete.

### Evidence

- Browser and builds, sanitized native mode and session digests, question and approval IDs and action types, HTTP/ACP outcomes, input/replay counts, actual model reply and exact file digests. Keep question wording and choices out of shared logs.

### Cleanup

- Retire fixture turns, close owner and stale contexts and remove disposable profiles, journals and fixture files after preserving sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SUITE-BG-01: Operate detached suite work through review, correction, questions and recovery

**User job:** Leave a bounded suite task running and later perform each separately scoped operator decision.

**Products:** Soulsteads Suite, Harness, Model Router

**Role:** Isolated engine operator and independent reviewer.

**Human gate:** true (approve the exact local route and review each fixture effect).

**Automation class:** cli

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Use a pinned suite image and immutable component/source record on one engine, an approved instrumented local `local-chat` route, an existing private data volume, an explicit scratch workspace and a separate stopped restore target. Hold a model response and file review on demand.
- Record the original default-profile digest and known old receipt. Prepare a bounded continuation and question-enabled task with independent markers and exact expected synthetic files. Do not submit tasks to a shared or production volume.

### Steps

1. From a piped new exec process run `soulsteads-suite background start --label LABEL -` and record the returned task ID and launch certainty. Close that exec and inspect the same running task from a fresh one.
2. With the task active, issue `background steer TASK_ID CORRECTION` once. Inspect the acknowledgement and the later recorded correction state or provider request. Retry the command only under a new explicit fixture authorization.
3. Inspect one held file operation using `background status TASK_ID --review` and deny it with its exact request ID. Review and approve a separate eligible write. For each task collect `background wait TASK_ID --follow --seconds 90 --result`. Independently compare the journal and actual file bytes, including the final newline, before scoring the model’s reply.
4. On the same volume start another task with `background start --questions`. Observe `needs_input` in redacted status and inspect through `background question TASK_ID`. Try a wrong task ID, stale answer and file approval against the question. Submit exactly one eligible `background answer TASK_ID REQUEST_ID 2` and check the real next reply.
5. Start and then stop or cancel a separate held task. Verify ordinary wait expiry leaves a task active, cancellation settles the exact task, and a process/container stop leaves accurate stopped/interrupted evidence. Inspect using `work` and the journal before taking any further action.
6. Restore a stopped backup on an independent disposable target with the same pinned image, then inspect the original receipt and question profile. Compare both volumes, profiles, recorded writes and Router/model counters without launching replacement work.

### Expected results

1. Launch acknowledges the exact worker lease or reports unconfirmed. Closing only the launcher does not stop its worker. Reopening reads the original task without another model dispatch.
2. A queued correction is not called applied until the matching journal or peer observation confirms delivery. A mismatched or stopped task cannot accept it, and no additional prompt turn is created.
3. The denied write has one denial, no successful write and unchanged or absent output. The approved operation has one successful write with exactly the reviewed bytes. A completed turn with zero tool calls fails the write check. Record missing or incorrect reply text separately, even when the file checks pass.
4. The separate question profile keeps the original defaults and receipts. Ordinary status omits question details. Only the exact outstanding numbered answer reaches the model. A question cannot be answered by approval or authorize a file operation.
5. Timeout of a local wait is distinct from cancellation. Stop, cancellation and interruption have exact task-scoped evidence and do not imply undo. `work` and recovery expose inspection rather than automatic replay.
6. Offline inspection on the restore target presents the same durable records and exact workspace bytes with controlled private ownership. The original volume is unchanged and neither instance duplicates work.

### Negative / recovery cases

- Compare stale receipt, unavailable Router, missing credential, unrelated task, worker death and cross-profile continuation. A failed model discovery at startup leaves the live workflow unqualified.
- Use a fixture reply that claims success without calling the tool, then a second fixture that performs the approved write but misreports the byte count. The first fails the effect check. The second preserves the verified write and fails the reply check. Retain the original result if a fresh task or revised prompt later succeeds.

### Pass criteria

- The selected engine completes the same running task across new exec processes, verifies one correction and each separately scoped decision, and preserves recoverable state and prior effects after stop/restore.

### Fail criteria

- Work is silently relaunched, a correction or question is applied to the wrong task, a decision is reused, a refusal writes a file, an approved write is missing or incorrect, old state is replaced, or restore replays work.
- A test accepts a reply as proof of a file change, skips the file check after an unexpected reply, or hides an unsuccessful first attempt.

### Blocked criteria

- The selected engine, exact image, approved model route, existing private data volume, held requests or independent restore fixture is unavailable.

### Evidence

- Image and component revisions, engine, approved route and served model, context size, masked task/run/attempt IDs, dispatch and tool counters, exact file/profile/state digests, original and restored volumes, stop and recovery observations.
- Keep the first attempt and each repeat separate. Record changes to the prompt, the terminal status, independent byte comparison and reply check for each attempt. Omit private task text and answers.

### Cleanup

- Settle held tasks, stop the disposable suite and Router, and remove only temporary containers and original/restore test volumes after recording private evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## Pass criteria

- Each selected variant has an independent run record with matched fixture, action and outcome evidence.
- Inspection, questions, choices and file approvals remain scoped to their documented session, task and attempt.

## Fail criteria

- An unrelated scope is used, a disallowed action occurs, a replay duplicates an effect, or an unrun observation is reported as qualified.
