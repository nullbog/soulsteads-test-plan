---
type: "Test Journey"
title: "Usage and compaction in a chat session"
description: "Verify an attached client's usage readout and deliberate compaction from a scoped chat."
tags: ["soulsteads", "test-plan", "journeys", "chat-session-commands"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-path: "journeys/34-chat-session-commands.md"
---

# Usage and compaction in a chat session

## CHAT-MENU-04: Inspect usage and compact only the attached session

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


## CHAT-MENU-05: Use scoped native session actions safely

**User job:** Cancel an active turn or inspect and compact the intended attached session from the provider's documented controls.

**Products:** Agent Messaging, Chat Connector, ACP, Harness

**Role:** Authorized chat fixture operator and independent session reviewer.

**Human gate:** false

**Automation class:** chat

**Severity:** P0

**Variants:** telegram, slack, discord, matrix, mattermost, whatsapp

### Preconditions / fixtures

- Use the selected synthetic provider, two isolated conversations and threads, two independently identified authorized actors plus a denied actor. Attach an instrumented compatible Harness session with a controllably held turn and another session with reduced capabilities; record its live command advertisement and exact provider entry points.
- Provision Discord's optional command IDs and the verified app or other native prerequisites where needed. For Slack, use addressed thread `!session`, `!cancel`, `!usage`, or `!compact`, optional slash commands with an exact same-channel message link, or the **Session** message shortcut. For Mattermost, use `/messaging_model cancel`, `usage`, or `compact`, or the individually registered argument-free aliases. Apply the same thread and actor checks to each entry point. [Slack linked controls](../tests/CHAT-SLACK-01.md) · [Mattermost registrations](../tests/CHAT-MM-01.md)
- Use Discord's registered `/messaging_cancel`, `/messaging_usage`, or `/messaging_compact`, Matrix's `!session` reaction or `!pick`, WhatsApp's linked self-chat `!session`, or Telegram's `/cancel`, `/usage`, and `/compact` text controls. Record which optional entries were provisioned and reached the receiver.

### Steps

1. Open the documented help or session control before a session exists and then in the selected live conversation. Compare available actions and their descriptions with the exact backend advertisement and current active turn.
2. Start a held harmless turn in conversation A. Request cancellation from the initiating actor through the selected documented entry point, then observe the backend's terminal state and independent effect counter.
3. Open a fresh control in A and request usage. Compare the response and known or missing token counts with the attached session and independent backend counters.
4. Request compaction once when advertised and eligible. Inspect the result, independent summary or checkpoint count, retained recent context and the other session's state.
5. Replay a used or expired selection, submit it as the other or denied actor and in conversation or thread B, and switch the attached backend before using an older control. Test unsupported commands and a concurrent held turn separately.
6. Simulate a lost acknowledgement for a state-changing action, inspect the outcome before issuing any new control, and restart the isolated consumer. Review guidance and the actual session state.

### Expected results

1. Controls do not create sessions or inference. They appear only when their required active turn or advertised capability exists, and descriptions explain session scope and that compaction changes context.
2. One request targets only the initiating actor's eligible turn in A. The acknowledgement reports a requested or unconfirmed cancellation rather than proving previously executed effects were undone; the backend and effect counter establish the actual result.
3. Usage is reported only for A's attached session, distinguishes unknown usage from zero and causes no ordinary inference, tool call or compaction.
4. One deliberate eligible compaction affects only the same session and produces a truthful result. The other session and its history remain unchanged.
5. Replayed, expired, wrong actor, wrong room or thread and stale-session controls cannot cancel, read or compact another binding. Unsupported and busy states are explicit and do not silently become ordinary prompts or create a new session.
6. An ambiguous response is not automatically repeated; inspection identifies any completed effect or leaves it unconfirmed. Restart does not replay a control or alter another session.

### Negative / recovery cases

- Use provider-supported duplicate delivery and modified identifiers, a missing provisioned command, invalid selection and actor without access; verify exact acknowledgement and zero unauthorized backend actions.
- If real provider accounts are used, follow the separately authorized [provider round trip](../tests/CHAT-SCOPE-04.md); a fixture does not establish actual provider delivery.

### Pass criteria

- The provider's documented entry point, actor and session binding, live capability, one-use state changes and truthful cancellation outcomes match independent counters.

### Fail criteria

- A stale or cross-scope control works, unsupported compaction is offered as executable, usage triggers inference, cancellation is represented as undo, or an uncertain change is retried automatically.

### Blocked criteria

- The selected provider fixture, required provisioned native entry point, independently observable sessions, held turn or capability advertisement is missing.

### Evidence

- Provider, Connector, Messaging and backend builds; masked room, actor and session digests; advertised action list; per-operation counts and observed cancellation, usage and compaction outcomes. Omit credentials, handles and transcript contents.

### Cleanup

- Settle only fixture turns, stop the synthetic provider and remove disposable chat, session and command registrations.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## Pass criteria

- Each selected provider variant has separate evidence for same-session usage, compaction and scoped cancellation.

## Fail criteria

- A partial run or a different provider or build is recorded as completing the selected variant.
