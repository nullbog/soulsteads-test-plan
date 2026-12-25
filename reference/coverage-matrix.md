---
type: "Test Reference"
title: "Coverage matrix"
description: "Soulsteads test plan concept: Coverage matrix."
tags: ["soulsteads", "test-plan", "reference"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "reference/coverage-matrix.md"
---

# Coverage matrix

For exact per-product first-use requirements, supported surfaces, and observed evidence, see [the product acceptance matrix](../docs/23-product-ui-acceptance-matrix.md).

| Area | Journey | Products |
|---|---|---|
| Discovery | 01 | Website |
| Identity | 02 | Messaging, Workboard, Manager, Skillstore, Router, Gateway, Forge |
| Talk to agent | 03 | Messaging, Chat Connector, ACP, Harness, Router |
| Shared work | 04 | Workboard, Harness, Home |
| Reviewed skills | 05 | Skillstore, Home, Harness |
| Scheduling | 06 | Forge, Workboard, Gateway |
| Approvals | 07 | Gateway, Workboard, Forge |
| Operations | 08 | Manager, all native apps |
| Persistent files | 09 | Computer, Harness, Messaging |
| Recovery/release | 10 | Entire suite |
| UI quality | 11 | Entire suite |
| Desired team jobs | 12 | Entire suite |
| Security/abuse | 13 | Gateway, Workboard, Skillstore, Messaging |
| Reliability/recovery | 14 | Entire suite |
| Scale/concurrency | 15 | Workboard, Forge, Gateway, Manager |
| Admin lifecycle | 16 | Entire suite |
| Install/onboarding | 17 | Website, Messaging, Workboard, Manager |
| Chat app integration | 18 | Messaging, Chat Connector, ACP |
| UI experience | 19 | Entire suite |
| Feature expectations | 20 | Entire suite |
| Manager-first onboarding | 21 | Website, Manager, Workboard |
| Manager guided setup | 22 | Entire suite |
| Manager web UI | 23 | Manager |
| Harness test runner | 24 | Entire suite |
| Contracts/protocols | 25 | ACP, Chat Connector and integration boundaries |
| Upgrade/backup/observability | 26 | Entire suite |
| Detailed UI states | 27 | Actual web UIs |
| Docs/examples/support | 28 | Entire suite |
| UI-first install, Tailscale, full Manager onboarding and real user tasks | [29](../journeys/29-ui-first-acceptance.md) | All supported web products; CLI/libraries separately |

## Pass criteria

- Reference is complete, current with named tests, and links resolve.
- Every entry maps to a test, product, journey, risk, fixture, or pattern with pass/fail criteria.

## Fail criteria

- Entry is orphaned, stale, duplicated, or points to missing criteria.
- Reference claims coverage that no named test proves.
