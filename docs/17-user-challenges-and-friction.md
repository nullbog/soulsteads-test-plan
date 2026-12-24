---
type: "Test Plan Document"
title: "User challenges and friction"
description: "Soulsteads test plan concept: User challenges and friction."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/17-user-challenges-and-friction.md"
---

# User challenges and friction

## Challenge map

| Challenge | User thought | Test response |
|---|---|---|
| Too many products | “Which one do I install?” | Wedge chooser and job kits |
| Empty first run | “Did it break?” | First-action empty states |
| Key vocabulary | “Which key is this?” | Auth help and role labels |
| Broad credentials | “Is this safe?” | Gateway scoped action proof |
| Chat vs state | “Where is the real record?” | Evidence links to board/run/receipt |
| Operator jargon | “What does resource/workload/lease mean?” | Plain-language next action |
| Platform limits | “Why won't it install?” | Fit check before command |
| Release drift | “Screenshot differs from app” | Release truth gate |
| Approval ambiguity | “What am I approving?” | Exact distinguishable approval |
| Team identity | “How do I add/remove people?” | Admin lifecycle tests |
| Recovery | “What already happened?” | Failure owner/retry/evidence |
| Mobile decisions | “Can I approve from phone?” | Mobile primary flows |

## Persona friction

- Solo builder: wants Telegram reply today; fears homework.
- Eng lead: wants PR/release proof; fears credential blast radius.
- Maintainer: wants triage help; fears noisy wrong automation.
- Operator: wants health/audit; fears false green and orphan keys.
- Support lead: wants drafts; fears customer-facing mistakes.
- Admin: wants invite/remove/backup; fears state loss.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
