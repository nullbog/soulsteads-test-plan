---
type: "Soulsteads Test Case"
title: "CHAT-MENU-01: Use a provider menu and verify the selected session"
description: "Executable Soulsteads test case CHAT-MENU-01."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-MENU-01"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 241
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector", "Harness"]
x-soulsteads-role: "Local provider fixture operator and independent session reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["local-interaction-fixture", "two-conversation-scopes", "menu-registration", "live-session-options"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["messaging", "chat-connector", "harness"]}
x-soulsteads-variants: ["telegram", "slack", "discord", "matrix", "mattermost", "whatsapp"]
---

# CHAT-MENU-01: Use a provider menu and verify the selected session

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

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
