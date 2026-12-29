---
type: "Soulsteads Test Case"
title: "CHAT-MENU-02: Match chat commands to each connected backend"
description: "Executable Soulsteads test case CHAT-MENU-02."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-MENU-02"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 242
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector", "ACP", "Harness"]
x-soulsteads-role: "Local client operator and independent command reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["provider-event-fixture", "client-capabilities", "held-turn", "isolated-client"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["messaging", "chat-connector", "client", "adapter"]}
x-soulsteads-variants: ["telegram-soulsteads", "telegram-pi", "telegram-opencode", "telegram-codex", "telegram-claude", "telegram-copilot", "slack-soulsteads", "slack-pi", "slack-opencode", "slack-codex", "slack-claude", "slack-copilot", "discord-soulsteads", "discord-pi", "discord-opencode", "discord-codex", "discord-claude", "discord-copilot", "matrix-soulsteads", "matrix-pi", "matrix-opencode", "matrix-codex", "matrix-claude", "matrix-copilot", "mattermost-soulsteads", "mattermost-pi", "mattermost-opencode", "mattermost-codex", "mattermost-claude", "mattermost-copilot", "whatsapp-soulsteads", "whatsapp-pi", "whatsapp-opencode", "whatsapp-codex", "whatsapp-claude", "whatsapp-copilot"]
---

# CHAT-MENU-02: Match chat commands to each connected backend

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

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
