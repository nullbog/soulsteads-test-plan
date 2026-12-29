---
type: "Soulsteads Test Case"
title: "CHAT-MENU-04: Inspect usage and compact only the attached session"
description: "Executable Soulsteads test case CHAT-MENU-04."
tags: ["soulsteads", "test-case", "34-chat-session-commands", "chat"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "CHAT-MENU-04"
x-soulsteads-source: "journeys/34-chat-session-commands.md"
x-soulsteads-phase: "34-chat-session-commands"
x-soulsteads-order: 274
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["transcript", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Agent Messaging", "Chat Connector", "ACP", "Harness"]
x-soulsteads-role: "Local provider fixture operator and independent session reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["provider-event-fixture", "two-conversation-scopes", "client-capabilities", "seeded-session-journals", "usage-and-compaction-counters", "held-turn"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["messaging", "chat-connector", "harness", "adapter"]}
x-soulsteads-variants: ["telegram", "slack", "discord", "matrix", "mattermost", "whatsapp"]
---

# CHAT-MENU-04: Inspect usage and compact only the attached session

Source: [journeys/34-chat-session-commands.md](../journeys/34-chat-session-commands.md)

**User job:** Read the current conversation's usage and deliberately request context compaction without starting work in another chat.

**Products:** Agent Messaging, Chat Connector, ACP, Harness

**Role:** Local provider fixture operator and independent session reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P1

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Use the matching loopback provider from [CHAT-MENU-01](../tests/CHAT-MENU-01.md), two allowed conversation scopes, a denied actor and an installed Harness build with isolated state. Use plain `/usage` and `/compact` in Telegram and the documented addressed `!usage` and `!compact` forms where the app reserves slash input. Use WhatsApp's linked self-chat fixture. Test the optional native command navigation when provisioned.
- Seed one short history and one compressible history with a distinctive recent exchange in each. Include model responses with both known and missing usage. The fixture identifies ordinary inference, tool-free summarization and tools independently. Capture the attached ACP session ID, advertised commands, journal record types and counters. Keep summaries, transcripts and private model details out of shared evidence.
- Prepare a profile that advertises usage without compaction, such as a supported Harness profile with a durable goal or bounded delegation. Use an alternate attached client with no usage command for the unavailable control. The fixture can hold and cancel work and return a summary that does not reduce context.

### Steps

1. In the unattached conversation request usage and compaction. From the selected provider's read-only menu or help, open usage and compaction guidance if present.
2. Attach the Harness client with an ordinary turn in each intended scope. Read the current command page and compare it with the ACP advertisement for that exact session. Try the same commands as the denied actor.
3. In the long-history conversation invoke usage twice. Compare known counts, partial or unknown reports and any configured limit with the fixture ledger. Check both conversation journals and the model and tool counters.
4. Request compaction in the short-history conversation. On a separate copy of the eligible history, have the fixture return a nonreducing summary. Inspect both results and compare each session and journal with the corresponding pre-command records.
5. Request compaction once in the eligible long-history conversation. Verify the provider request count and operation shape, then reopen usage and send one harmless follow-up that relies on the retained recent exchange.
6. Hold a separate request in the same conversation and try usage or compaction while it is active. Cancel the held request, retire any pending menu, and try a fresh eligible command after settlement.
7. Switch to the reduced-capability profile and then to the alternate client. Reopen command help and try an older navigation choice or typed unsupported command. Compare the visible capability and observed request counts.
8. Restart the isolated client and consumer with the successful session's saved state. Resume the original conversation, read usage and verify the saved compaction result and ordinary follow-up behavior.

### Expected results

1. Harness gives guidance to start or resume a chat. The commands and read-only navigation create no session or inference request. Navigation describes deliberate compaction without invoking it.
2. The active catalog matches the attached session and configured profile, with unsupported commands omitted or explained. The denied actor observes no private session details and causes no backend work.
3. Usage reports the correct known input and output totals and distinguishes missing usage from zero. The readout stays in the correct conversation and causes no model, checker, MCP or tool call and no compaction checkpoint.
4. Refusal or an unconfirmed summary preserves the original session and history and creates no usable compaction checkpoint. A rejected summary can still contribute reported token use, with at most one summary request per command.
5. One tool-free summarization request uses the selected approved model. The original requirements and journal records remain available and the current context retains the documented recent tail. The displayed result reports the compaction outcome and the follow-up uses the same session. Usage reflects reported summary cost.
6. A second operation cannot silently overlap the held turn. Cancellation prevents further work from that request, with any already reported usage retained. The next valid command uses the live session and counts once.
7. The reduced profile omits compaction and the alternate client only offers commands it actually supports. An earlier menu cannot invoke a command against a newly attached session. Unsupported input gets truthful guidance rather than becoming an ordinary model prompt.
8. Reopening preserves the conversation identity, recorded compaction and usage. It does not repeat the compaction or replay the previous command.

### Negative / recovery cases

- Send arguments, an attachment caption containing a command, a quoted command and a form the selected backend documents as invalid. No unintended usage read, compaction or ordinary prompt is dispatched through the command path.
- Drop the provider acknowledgment after one confirmed compaction and replay the same event. Verification of the stored outcome and next fresh command must establish that no duplicate summary request or checkpoint occurred.
- If the client reports a timeout, unavailable usage or refused compaction, retain the original state and retry only with a new authorized command after observing settlement.

### Pass criteria

- Every usage, refusal and compaction result matches the intended live session and the independent counters. The two scopes, unsupported profiles, concurrent turn and restart have separate observations.

### Fail criteria

- Read-only discovery prompts a model, usage hides unknown counts, a stale control invokes work in another session, a refusal alters recoverable history, or replay creates another compaction.

### Blocked criteria

- The fixture cannot distinguish ordinary inference from compaction, inspect usage independently, represent current and reduced capabilities, or hold and cancel a turn. Record the missing condition.

### Evidence

- Provider and client builds, advertised commands, anonymized session and conversation IDs, per-command counters, retained record types, checkpoint digest and restart result. Keep journal content, summaries, callback handles and model request bodies private.

### Cleanup

- Finish or cancel fixture turns, stop consumers and clients, and remove only disposable client homes, fixture registrations and journal copies.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## Pass criteria

- Each selected provider variant has separate evidence for the same-session usage and compaction contract.

## Fail criteria

- A partial run or a different provider or build is recorded as completing the selected variant.
