---
type: "Soulsteads Test Case"
title: "HARN-LIVE-03: Apply, undo and redo one reviewed edit"
description: "Executable Soulsteads test case HARN-LIVE-03."
tags: ["soulsteads", "test-case", "33-harness-workflows", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-LIVE-03"
x-soulsteads-source: "journeys/33-harness-workflows.md"
x-soulsteads-phase: "33-harness-workflows"
x-soulsteads-order: 267
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture owner inspecting ACP diffs and CLI confirmations, with an independent evidence reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "reviewed-edit-baseline"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["harness", "model-runtime", "acp-client"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# HARN-LIVE-03: Apply, undo and redo one reviewed edit

Source: [journeys/33-harness-workflows.md](../journeys/33-harness-workflows.md)

**User job:** Approve precise file changes then recover and reapply them through a reviewed receipt.

**Products:** Harness

**Role:** Fixture owner inspecting ACP diffs and CLI confirmations, with an independent evidence reviewer.

**Human gate:** true (require separate approval of the exact edit, undo, and redo).

**Automation class:** cli

**Severity:** P1

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use a private workspace and profile with `read_file` and `edit_files` only. Write `notes.txt` with four LF-terminated lines `RETAIN_TOP`, `OLD_STATUS`, `DROP_THIS_LINE`, and `RETAIN_BOTTOM`.
- Use the real model, an ACP permission-capable client, and a local filesystem supporting Harness's reviewed exchange. Keep byte copies of the original and expected edited fixtures outside the granted workspace.

### Steps

1. In an ACP session ask the model to read `notes.txt` and submit one `edit_files` call with two changes. Replace `OLD_STATUS` with `NEW_STATUS` and delete `DROP_THIS_LINE` including its trailing newline.
2. Inspect the one permission request's two numbered fragments. Approve that exact review once. Read the recovery ID from the tool result or `"$HARNESS" --home "$STATE" workspace-edit recover`.
3. Run `"$HARNESS" --config "$PROFILE" --home "$STATE" workspace-edit revert "$EDIT_ID"`. Review the inverse diff and compare the file with its edited byte copy.
4. Repeat the same revert command with `--confirm "$UNDO_CODE"` after owner approval. Save the new recovery ID and compare the file with the original bytes.
5. Preview a revert of the new recovery ID and repeat it with its own `--confirm "$REDO_CODE"` after approval. Compare the result with the expected edited bytes.
6. Invoke `workspace-edit revert "$EDIT_ID"` again using the same profile and home. Check the error and final file bytes.

### Expected results

1. The model reads the correct file and offers one tool call containing both exact replacements.
2. The permission contains the replacement and deletion, one approval creates one recovery ID, and the updated file matches the expected edited bytes.
3. The preview restores the old status and deleted line in order and offers a confirmation. The file still contains the edited bytes.
4. The confirmed operation yields a separate recovery ID and restores the original file byte for byte.
5. Reverting the undo produces the expected edited file byte for byte.
6. The earlier recovery ID is refused against the changed installed identity. The latest edited bytes still match the fixture.

### Negative / recovery cases

- Replace an eligible file between preview and confirmation in a separate disposable batch. Verify the stale approval is refused before the batch writes. Use ordinary `workspace-edit recover` to inspect any incomplete result before making another change.

### Pass criteria

- Two exact edits are approved together, each inverse is previewed and confirmed separately, and the original and edited versions match their expected bytes.

### Fail criteria

- An edit runs without its specific approval, a preview changes a file, undo or redo differs from the fixture, or a stale inverse replaces recent work.

### Blocked criteria

- An eligible profile, local model, review-capable client, supported filesystem, or the owner for the three confirmations is unavailable.

### Evidence

- Redacted ACP diff, approval and tool records, recovery and confirmation outcomes, byte comparisons, and stale-review refusal.

### Cleanup

- Close the ACP session and remove only the fixture and its private recovery data after recording the results.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
