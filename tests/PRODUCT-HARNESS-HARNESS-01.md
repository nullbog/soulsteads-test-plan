---
type: "Soulsteads Test Case"
title: "PRODUCT-HARNESS-HARNESS-01: Inspectable agent session"
description: "Executable Soulsteads test case PRODUCT-HARNESS-HARNESS-01."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-HARNESS-HARNESS-01"
x-soulsteads-source: "products/harness.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 192
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-HARNESS-HARNESS-01: Inspectable agent session

Source: [products/harness.md](../products/harness.md)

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
