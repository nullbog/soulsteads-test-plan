---
type: "Test Plan Document"
title: "Chat app integration"
description: "Soulsteads test plan concept: Chat app integration."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/14-chat-app-integration.md"
---

# Chat app integration

Chat is the wedge and escalation surface. It should not become the only state/audit system.

## Supported surfaces to define/test

| Surface | Role | Must prove |
|---|---|---|
| Private Workspace | One-owner browser chat | Sign-in, backend identity, transcript, stop/approval, mobile |
| Telegram | Flagship phone wedge | Bot setup, user allowlist, message/reply, approval, attachments |
| Slack | Team channel | Manifest/app setup, channel/thread mapping, mentions, approvals |
| Discord | Community/team | Bot permissions, trigger prefix clarity, thread behavior |
| Matrix/Mattermost | Self-hosted teams | Homeserver/team setup, room mapping, E2EE/limits labeled |
| WhatsApp | Reach | Off/limited status honest, policy constraints |
| WebChat fixture | Developer test bench | Formatting/tools/errors/disconnect/approval scenarios |

## Chat UX contract

- User knows which agent/backend/workspace/model is answering.
- Long turns show progress, tool activity, stop/cancel, and final status.
- Approvals show exact action, destination, expiry, approve/deny consequence.
- Attachments state size/type handling and whether file is opened/executed.
- Thread/channel mapping prevents cross-project leakage.
- Bot identity/allowlist prevents strangers commanding agents.
- Chat links to Workboard/Forge/Gateway evidence instead of replacing it.
- Notifications escalate decisions/blockers, not every log line.

## Known challenges

- Connector setup can funnel users into source builds and admin-console archaeology.
- Bot tokens/user IDs/channel IDs are confusing and secret-bearing.
- Platform limits differ: threads, buttons, attachments, message edits, rate limits.
- Private Workspace is one-owner; team chat claims must not overstate it.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
