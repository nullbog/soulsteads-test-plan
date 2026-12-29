---
type: "Soulsteads Test Case"
title: "CHAT-MENU-03: Decide a tool request in its original chat"
description: "Executable Soulsteads test case CHAT-MENU-03."
tags: ["soulsteads", "test-case", "30-chat-routing-and-settings", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-MENU-03"
x-soulsteads-source: "journeys/30-chat-routing-and-settings.md"
x-soulsteads-phase: "30-chat-routing-and-settings"
x-soulsteads-order: 249
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector", "ACP", "Harness"]
x-soulsteads-role: "Enrolled Workspace owner, requesting operator and a second permitted user acting as reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["provider-event-fixture", "two-conversation-scopes", "approval-receipt", "held-turn", "disposable-workspace", "tool-attempt-counter"], "required_roles": ["owner", "operator", "reviewer"], "required_build_keys": ["messaging", "chat-connector", "harness", "adapter"]}
x-soulsteads-variants: ["telegram", "slack", "discord", "matrix", "mattermost", "whatsapp"]
---

# CHAT-MENU-03: Decide a tool request in its original chat

Source: [journeys/30-chat-routing-and-settings.md](../journeys/30-chat-routing-and-settings.md)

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
