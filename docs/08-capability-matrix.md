---
type: "Test Plan Document"
title: "Capability matrix"
description: "Soulsteads test plan concept: Capability matrix."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/08-capability-matrix.md"
---

# Capability matrix

Use this matrix to avoid testing a product for a job it does not own, and to spot missing handoffs between products.

| Capability | Primary owner | Supporting pieces | User-visible proof |
|---|---|---|---|
| Chat with agent | Messaging | ACP, Chat Connector, Harness | Transcript, backend identity, approval state |
| Shared ownership | Workboard | Messaging, Manager | Issue owner/worker/reviewer/next actor |
| Scheduled/on-demand runs | Forge | Workboard, Gateway | Run steps, schedule, receipts |
| Scoped external actions | Gateway | Messaging, Workboard | Policy, approval, audit receipt |
| Reviewed skills | Skillstore | Home, Harness | Version, digest, reviewer, rollback |
| Portable agent definition | Home | Skillstore, Harness | Git-tracked files, verify summary |
| Replaceable runtime | Harness/ACP | Router, Home | Session journal, goal status |
| Model capacity/policy | Model Router | Harness | Alias, route health, capability errors |
| Isolated workspace | Computer | Harness, Gateway | Persistent files, viewer control state |
| Fleet visibility | Manager | Native apps, Vault | Reachable/observed/controlled/needs-setup |
| Discovery/install | Website | READMEs, releases | Canonical path, platform limits, demo |
| Embeddable chat | Chat Connector | ACP | Fixture scenarios, host boundary |

## Ownership rules

- Workboard owns shared state, not execution truth.
- Forge owns run/schedule evidence, not issue ownership.
- Gateway owns external-action permission, not model reasoning.
- Skillstore owns reviewed skill versions, not agent memory.
- Manager observes/launches; native apps own their sessions unless explicitly integrated.
- Messaging escalates decisions; it should not become the only audit trail.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
