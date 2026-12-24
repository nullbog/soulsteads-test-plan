---
type: "Test Journey"
title: "Persistent workspace"
description: "Soulsteads test plan concept: Persistent workspace."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/09-persistent-workspace.md"
---

# Persistent workspace

Computer workspace files and browser control survive chat/session loss.



## COMP-01: Prerequisite guidance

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

## COMP-02: Report survives chat

**User job:** Agent creates report; human retrieves tomorrow.

### Steps

1. Init/start workspace.
2. Import CSV/input.
3. Agent creates report.
4. Stop workspace.
5. Restart and open report/viewer.
6. Take browser control and hand back.

### Pass criteria

- Files persist after stop/session loss.
- Viewer key private/session-bound.
- Control owner explicit at all times.

### Fail criteria

- Closing viewer silently returns/changes control.
- Report location unknown after session ends.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
