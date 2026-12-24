---
type: "Test Plan Document"
title: "UI experience principles"
description: "Soulsteads test plan concept: UI experience principles."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/13-ui-experience-principles.md"
---

# UI experience principles

Soulsteads UI should feel like one team system, not thirteen operator consoles.

## Principles

1. **Job before inventory.** First screen answers: what can my team do next?
2. **Identity always visible.** Human/agent, role, project, backend, workspace, and permission boundary are never guesses.
3. **One primary action.** Empty states and detail pages lead with the next useful action.
4. **Attention is a queue.** Approvals, blockers, review requests, failures, and expiring claims aggregate with owner/expiry.
5. **Evidence beside state.** Done means criteria, output, tests, approvals, and receipts are one click away.
6. **Plain language first, operator detail second.** Raw JSON/config/logs live behind details/advanced.
7. **Consistent console shell.** Auth help, status chips, tables, empty states, toasts, dialogs, and next-step cards behave the same across products.
8. **Mobile is for decisions.** Approve, review, check status, and unblock from phone; deep configuration can stay desktop.
9. **No false green.** Reachable, observed, controlled, stale, and needs-setup are different states.
10. **Release truth in UI.** Version/build/maturity/source-only labels match what user installed.

## Shared patterns to test

- Auth help: which key, where found, lost-key recovery, role difference.
- Empty state: why empty, first action, optional demo/disposable sample.
- Attention card: object, owner, expiry, exact action, evidence link.
- Status chip: state + reason + freshness.
- Table row: human name first, ID copyable, contextual action names.
- Dialog: exact request, consequence, cancel leaves visible no-op status.
- Toast/banner: result, next step, undo/retry when safe.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
