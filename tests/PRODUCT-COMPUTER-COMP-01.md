---
type: "Soulsteads Test Case"
title: "PRODUCT-COMPUTER-COMP-01: Prerequisite guidance"
description: "Executable Soulsteads test case PRODUCT-COMPUTER-COMP-01."
tags: ["soulsteads", "test-case", "computer", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-COMPUTER-COMP-01"
x-soulsteads-source: "products/computer.md"
x-soulsteads-phase: "computer"
x-soulsteads-order: 184
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-COMPUTER-COMP-01: Prerequisite guidance

Source: [products/computer.md](../products/computer.md)

**Related journey:** [COMP-01](../tests/COMP-01.md) (same user capability, independently scoped product check).

**User job:** Start persistent agent workspace.

### Steps

1. Run doctor without Podman/Docker.
2. Run invalid subcommand/workspace name.
3. Read help.

### Pass criteria

- Doctor gives install and image preload steps.
- Invalid command shows relevant subcommand help.

### Fail criteria

- Missing Podman named with no next step.
- Status --help treated as workspace name.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
