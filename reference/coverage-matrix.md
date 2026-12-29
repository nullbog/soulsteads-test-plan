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
| Channel discovery, reply policy, provider menus, ordinary owner settings, reviewed native files, active corrections and verified changes | [30](../journeys/30-chat-routing-and-settings.md) | Messaging, Chat Connector, ACP, Harness |
| Product images, combined browser actions, independent skill review, suite background tasks, reviewed Messaging opt-in and stored-mode recovery | [31](../journeys/31-container-installation.md) | Twelve packaged products and the suite |
| Disable and restore UI access, first-use headless setup, API continuity, browser tasks and cross-product session isolation | [32](../journeys/32-web-ui-controls.md) | Service UIs, Manager and explicit viewer exceptions |
| Plan and Build, effort, turn history, undo and redo, statistics, terminal drafts and permissions | [33](../journeys/33-harness-workflows.md) | Harness, ACP and real local models |
| Scoped provider session actions, usage and compaction | [34](../journeys/34-chat-session-commands.md) | Messaging, Chat Connector, ACP, Harness |
| Native background tasks, scoped decisions, reviewed Workboard goal workers, charged checkpoints and standalone operator questions | [35](../journeys/35-harness-background.md) | Harness and Workboard on local and authorized hosted lanes, plus standalone Docker and rootless Podman |
| Locked Connector package and keyless private model setup | [36](../journeys/36-connector-package-private-model.md) | Messaging, Chat Connector, Harness |
| Slack links and shortcuts, Mattermost aliases and legacy, Discord and Slack owner settings, scoped work, mixed file edits, ACP and Workspace questions, and suite detached recovery | [37](../journeys/37-scoped-chat-and-harness-work.md) | Messaging, Chat Connector, ACP, Harness, Model Router and the suite |
| Offline and live diagnostics, named child roles and progress, recoverable ACP removal, full-screen questions, and offline session handoff privacy | [38](../journeys/38-harness-route-and-recoverable-controls.md) | Harness and ACP |
| Four-platform GitHub release, historical anonymous qualification, public registry SDK and safe future publication rehearsal | [39](../journeys/39-connector-release.md) | Chat Connector |
| Native package provenance, omitted dependency licenses and Linux notice comparisons | [40](../journeys/40-native-notices.md) | Forge, Gateway, Manager, Messaging, Router and Workboard |
| Native service paths and permissions, private diagnostics and saved chat controls | [41](../journeys/41-configuration-checks.md) | Model Router, Agent Messaging and Chat Connector |

## Pass criteria

- Reference is complete, current with named tests, and links resolve.
- Every entry maps to a test, product, journey, risk, fixture, or pattern with pass/fail criteria.

## Fail criteria

- Entry is orphaned, stale, duplicated, or points to missing criteria.
- Reference claims coverage that no named test proves.
