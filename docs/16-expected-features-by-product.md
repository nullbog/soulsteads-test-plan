---
type: "Test Plan Document"
title: "Expected features by product"
description: "Soulsteads test plan concept: Expected features by product."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/16-expected-features-by-product.md"
---

# Expected features by product

These are user expectations to test, not roadmap promises. Label missing features honestly.

| Product | Expected to work | Challenge |
|---|---|---|
| Website | Choose job, demo, install CTA, limits | Hero/category, stale claims |
| Messaging | Chat, connectors, approvals, attachments, stop | Backend identity, connector setup |
| Chat Connector | Embeddable provider contract | Host owns auth/history/actions |
| ACP | Host launches agent, permissions, cancel | Workspace boundary/env |
| Harness | Session, tools, approvals, goal evidence | Dense CLI/JSON, TUI clarity |
| Home | Portable agent definition, verify, skill import | Output volume, path safety |
| Workboard | Shared issues, claims, evidence, review | Agent onboarding, lease clarity |
| Forge | Workflows, schedules, runs, approvals | First workflow, Postgres, density |
| Gateway | Scoped routes, approvals, audit, revoke | Policy authoring, approval identity |
| Skillstore | Submit/review/install/rollback | Queue naming, role/identity |
| Router | Alias, route health, capability errors | Model prerequisite, credential split |
| Computer | Persistent workspace, viewer, artifacts | Podman/image prerequisites |
| Manager | Inventory, health, apps, setup, vault | False green, fragmented sign-in |

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
