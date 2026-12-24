---
type: "Soulsteads Test Case"
title: "FORGE-03: Operator surfaces"
description: "Executable Soulsteads test case FORGE-03."
tags: ["soulsteads", "test-case", "06-scheduled-readiness", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "FORGE-03"
x-soulsteads-source: "journeys/06-scheduled-readiness.md"
x-soulsteads-phase: "06-scheduled-readiness"
x-soulsteads-order: 26
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["FORGE-02"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# FORGE-03: Operator surfaces

Source: [journeys/06-scheduled-readiness.md](../journeys/06-scheduled-readiness.md)

Depends on: [FORGE-02](FORGE-02.md)

**User job:** Configure providers/runners/plugins/settings safely.

### Steps

1. Open Agents, Queues, Approvals, Operations, Skills, Providers,
   Settings, Transfer, Plugins.
2. Search/group settings.
3. Validate provider/runner/plugin before save/install.

### Pass criteria

- Advanced surfaces labeled advanced.
- Raw JSON fields have examples/validation.
- Settings grouped/searchable with plain descriptions.

### Fail criteria

- Long raw-key list with no grouping.
- Duplicate labels make actions ambiguous.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
