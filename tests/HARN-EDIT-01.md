---
type: "Soulsteads Test Case"
title: "HARN-EDIT-01: Approve one mixed file batch and review its inverse before undo and redo"
description: "Executable Soulsteads test case HARN-EDIT-01."
tags: ["soulsteads", "test-case", "37-scoped-chat-and-harness-work", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-EDIT-01"
x-soulsteads-source: "journeys/37-scoped-chat-and-harness-work.md"
x-soulsteads-phase: "37-scoped-chat-and-harness-work"
x-soulsteads-order: 297
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness", "ACP"]
x-soulsteads-role: "Workspace user, operator approving each diff and independent file reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["private-project-and-recovery-home", "approved-local-model-route", "mixed-edit-and-creation-fixtures", "stale-and-partial-outcome-controls"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "acp-client", "model-runtime"], "variant_model": {"qwen38": "qwen38"}}
x-soulsteads-variants: ["qwen38"]
---

# HARN-EDIT-01: Approve one mixed file batch and review its inverse before undo and redo

Source: [journeys/37-scoped-chat-and-harness-work.md](../journeys/37-scoped-chat-and-harness-work.md)

**User job:** Create an absent UTF-8 file while replacing text in an existing file, then safely undo or reapply the confirmed batch.

**Products:** Harness, ACP

**Role:** Workspace user, operator approving each diff and independent file reviewer.

**Human gate:** true (review exact fixture bytes and each inverse before applying them).

**Automation class:** cli

**Severity:** P0

**Variants:** qwen38

### Preconditions / fixtures

- Use private Harness state outside a disposable project with a separate existing parent directory and fixture files. Grant `edit_files` only where intended. Prepare a mixed request with exact old/new text and `{path,create:true,new_string}` containing the whole new file, including an empty creation case.
- Use an approved qwen38 local ACP model for the real-model path and a fixed synthetic fixture for timing faults. Record mode and inode, controlled concurrent destination or replaced inode, and a later-operation failure to exercise partial outcomes.

### Steps

1. Run `workspace-edit preview --edits REQUEST` before creating the home. In a separate copy use a live ACP prompt to request the same mixed batch. Record complete preview contents, operation types, exact review request count and pre-approval filesystem state.
2. Confirm a valid mixed review once through the selected entry point. Read the manifest/outcome through `workspace-edit recover` and record installed bytes and permissions.
3. Preview `workspace-edit revert EDIT_ID`, confirm its exact inverse, inspect the new recovery ID and the preserved copy. Preview another revert of that ID and reapply when the target is absent.
4. Repeat the undo on a fresh batch after replacing the created inode with another file containing the same bytes. Separately occupy the target after a redo preview and retain the conflicting file.
5. Attempt a symlinked or missing parent, an already occupied target, duplicate creation and replacement for one path, and a concurrent creation. Force a later refusal after one successful file operation and inspect which files are eligible for reversal.
6. Remove the durable applied outcome on a disposable interrupted copy, inspect its recovery record, and attempt a revert. Compare journals, counters and exact bytes across all offline inspections.

### Expected results

1. A single review shows the exact replacement fragments and the entire creation, including explicit empty-file intent. No file, recovery state or workspace directory is created by preview or while ACP awaits permission.
2. The approved batch changes only eligible reviewed paths. The new regular file is mode 0600 and the report records confirmed outcomes and the batch ID. No existing destination is overwritten.
3. Undo reverses the existing text and moves the confirmed unchanged created inode to its recovery name. Redo shows a creation and restores exactly the reviewed bytes only into the absent destination.
4. A same-byte replacement inode does not authorize removal. An occupied redo destination blocks the stale inverse, preserving both the fixture’s other paths and the other writer’s file.
5. Unsafe or ambiguous requests are refused. At most one concurrent creation wins and no one overwrites the winner. Partial recovery names each applied, refused or unattempted file, and an inverse covers only confirmed applied work.
6. An unrecorded outcome remains uncertain and cannot be undone automatically. Inspection and offline reversal make no inference and do not rewrite the originating journal.

### Negative / recovery cases

- For a missing original created path, `--original` cannot present an empty file as a recovered original. A later attempt to reverse a changed or incomplete batch requires independent inspection.

### Pass criteria

- One mixed review authorizes exact scoped bytes, independent undo and redo work, stale and concurrent changes are preserved, and recovery identifies only proved outcomes.

### Fail criteria

- A creation overwrites an existing file, an unreviewed action runs, an unconfirmed outcome is replayed, or undo removes a different inode.

### Blocked criteria

- The exact Harness build, isolated workspace, disposable concurrency fixture, recoverable state or approved local ACP peer for the live path is missing.

### Evidence

- Exact build and model identities, request/approval counts, diff and staged operation shapes, before/after digests and mode/inode comparisons, recovery statuses, provider count and unchanged journal digests.

### Cleanup

- Recover or copy inspected displaced data before removing only disposable workspaces, review state and synthetic fixtures.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
