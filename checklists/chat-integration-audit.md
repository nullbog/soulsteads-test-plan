---
type: "Test Checklist"
title: "Chat integration audit"
description: "Soulsteads test plan concept: Chat integration audit."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/chat-integration-audit.md"
---

# Chat integration audit

Use [journey 30](../journeys/30-chat-routing-and-settings.md) and retain one result per provider.

- [ ] Resolve a direct chat URL and invitation controls, verify canonical room ID after restart
- [ ] Test Slack and Discord mention-only and all-message policy with excluded senders and rooms
- [ ] Reopen all onboarding choices and verify approved agent directory from ordinary owner Configuration
- [ ] Preserve original history while adding native Harness and changing backend
- [ ] Keep synthetic delivery evidence separate from real-account authorization and delivery

- [ ] Bot/app setup guided
- [ ] Allowlist/identity boundary
- [ ] Channel/thread/project mapping
- [ ] Agent/backend/workspace visible
- [ ] Progress/tool activity/stop/cancel
- [ ] Attachment handling labeled
- [ ] Approval exact/expiry/audit link
- [ ] Disconnect/retry recovery
- [ ] Notification escalation rules
- [ ] Platform limits honest

## Pass criteria

- Every required checklist item is checked with evidence linked.
- Any unchecked item is explicitly marked blocked with owner and next step.
- No P0/P1 failure is hidden by a partial pass.

## Fail criteria

- A required item is unchecked without blocked reason.
- Evidence is missing, stale, or from a different build/baseline.
- A known failure is marked pass without retest evidence.

## Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
