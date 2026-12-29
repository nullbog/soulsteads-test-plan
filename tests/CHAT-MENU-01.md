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
| Telegram | Private chat command list and `/commands` | Exact chat and language, inline keyboard, sender and callback receipt |
| Slack | Configured `/messaging_commands` and addressed `!model` in the existing thread | Private response and thread-bound selection. A slash payload alone cannot select an inferred thread |
| Discord | Provisioned guild commands including `/messaging_commands` and `/messaging_model` | Configured app, guild, command and channel or thread, private component result |
| Matrix | Addressed `!commands` and `!model` in an eligible conversation | Numbered reaction on the offered event, typed choice alternative, no option name in the public reaction key |
| Mattermost | Provisioned `/messaging_help` and `/messaging_model` in the original thread | Private dropdown, exact server and callback scope, status receipt |
| WhatsApp | `!commands` and `!model` in the linked account’s self-chat | Numeric native reply quoting the menu message and a separate typed choice alternative |

### Steps

1. Start from an existing authorized session and open the command list. Compare visible actions with the configured provider surface and account’s permissions.
2. Open the model picker, inspect the selected model and count, choose a different advertised option and request its current status.
3. Ask for reasoning effort and then mode in the same conversation using the app’s supported menu or arguments. Choose a supported level and Plan, then read each value back.
4. Repeat a completed selection and try a still-valid choice in the other user or room. Replay after expiry, replacement of the original session and restart.
5. Simulate a failed menu delivery or a client that intercepts slash commands. Use the documented alternate input in a fresh eligible session, then send an ordinary message.
6. Compare the two conversation records and all provider and backend counts. Inspect the owner’s previous command registrations and any existing language-specific customizations.

### Expected results

1. The provider-specific entry point is discoverable. Help accurately identifies available actions, required permissions and typed alternatives. It does not start a second session.
2. A single accepted choice changes the first conversation once. The correct current ID is visible in its status. The action does not issue a model prompt.
3. The chosen effort and Plan values are bound to the original session. Build remains available. Only a matching explicitly advertised choice can change its own setting.
4. The other identity and conversation cannot use this receipt. A replay, stale menu or previous-process choice produces no further mutation or model request.
5. The fallback identifies the intended session and presents actionable guidance. The permitted ordinary message still completes once. A failed menu does not cause repeated provider posts.
6. Only selected live controls changed. The second session and unrelated operator registrations remain intact. No participant receives credentials, private menu data intended for someone else or a provider callback secret.

### Negative / recovery cases

- Offer a model list beyond the app’s button or message limit. Show a bounded usable subset and instructions to obtain remaining choices. Reject an ambiguous choice, restore the valid list and confirm a fresh selection works.
- Disable the optional native registration or interactive capability and repeat the documented text path. A missing client feature must never be reported as a delivered native menu.
- Use an out-of-scope thread or unauthorized sender under both group response modes. A menu request must not bypass room admission or mention policy.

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
