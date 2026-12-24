---
type: "Soulsteads Test Case"
title: "COMP-01: Prerequisite guidance"
description: "Executable Soulsteads test case COMP-01."
tags: ["soulsteads", "test-case", "09-persistent-workspace", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "COMP-01"
x-soulsteads-source: "journeys/09-persistent-workspace.md"
x-soulsteads-phase: "09-persistent-workspace"
x-soulsteads-order: 36
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# COMP-01: Prerequisite guidance

Source: [journeys/09-persistent-workspace.md](../journeys/09-persistent-workspace.md)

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
