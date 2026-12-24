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
