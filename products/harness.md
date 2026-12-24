---
type: "Product Test Surface"
title: "Agent Harness"
description: "Soulsteads test plan concept: Agent Harness."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/harness.md"
---

# Agent Harness

Inspectable agent sessions, tools, journal, goal status.



## PRODUCT-HARNESS-HARNESS-01: Inspectable agent session

**Related journey:** [HARNESS-01](../tests/HARNESS-01.md) (same user capability, independently scoped product check).

**User job:** Run agent and review what happened.

### Steps

1. Configure Harness through Router alias.
2. Run one-shot task.
3. Open chat; use /help, /status, /session, /skill, /exit.
4. List sessions and open human summary.
5. Check goal status for goal and non-goal sessions.

### Pass criteria

- Summary shows agent, model, workspace, tools, status, usage.
- Capabilities has plain-language summary before JSON.
- Human error remains human with --human.

### Fail criteria

- First success is only large JSON.
- TUI/config entry point undiscoverable.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
