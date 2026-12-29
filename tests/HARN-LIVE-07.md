---
type: "Soulsteads Test Case"
title: "HARN-LIVE-07: Inspect and reverse an approved batch by conversation turn"
description: "Executable Soulsteads test case HARN-LIVE-07."
tags: ["soulsteads", "test-case", "33-harness-workflows", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-LIVE-07"
x-soulsteads-source: "journeys/33-harness-workflows.md"
x-soulsteads-phase: "33-harness-workflows"
x-soulsteads-order: 279
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Local workspace owner and independent reviewer of changes to the disposable files."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "reviewed-edit-baseline", "turn-journal", "offline-recovery"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["harness", "model-runtime", "acp-client"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# HARN-LIVE-07: Inspect and reverse an approved batch by conversation turn

Source: [journeys/33-harness-workflows.md](../journeys/33-harness-workflows.md)

**User job:** Find the change that came from a specific conversation, inspect it offline and undo or reapply only that reviewed batch.

**Products:** Harness

**Role:** Local workspace owner and independent reviewer of changes to the disposable files.

**Human gate:** true (the owner reviews the exact live edit and every inverse before confirming)

**Automation class:** cli

**Severity:** P0

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use a disposable profile with the current `edit_files` grant, two text files with unique lines and a separate control. Retain an exact before-copy and the selected model ID. Use the same agent, home and admitted project on every CLI invocation.
- Use a client that records the session ID and tool results. Count provider requests, file digests and journal bytes independently. Keep recovery records and review codes private.

### Steps

1. Ask the selected real model for one two-fragment `edit_files` batch in the fixture files. Review and approve the exact preview. Send a different harmless turn, close the client and record the final journal digest.
2. In a new process run `"$HARNESS" --config "$PROFILE" --home "$STATE" workspace-edit history "$SESSION"`. Select the edit's run and repeat with `--run "$RUN"`.
3. Run `"$HARNESS" --config "$PROFILE" --home "$STATE" workspace-edit turn "$SESSION" "$RUN" "$EDIT_ID"`. Compare the proposed inverse against the original bytes and inspect both targets before confirming.
4. Repeat the same command with `--confirm "$REVIEW_CODE"`. Verify each restored file and the untouched control. Inspect the run again in another process.
5. Locate the new recovery ID under `revisions`. Review the inverse of that ID with the same `turn` command. Use its fresh confirmation code and compare with the edited snapshot.
6. Try the obsolete original receipt. Preview another eligible reversal, save one target manually, then attempt the reviewed confirmation. Recheck every file, the journal digest and provider request count.

### Expected results

1. Exactly one approved batch changes the designated fragments. The other turn adds no edit and the control retains its original bytes.
2. History attributes the target paths and recovery ID to the correct run. The filtered view excludes unrelated runs, opens after restart and needs no further model requests.
3. The preview describes only the two intended inverse changes. All workspace files stay byte-identical to the edited snapshot during review.
4. Both targets match the original bytes. The control is unchanged and history records the undo under the original batch with a new recovery ID.
5. The edited bytes return exactly. The reapply action appears in revision history without rewriting the conversation journal.
6. The stale receipt and the changed file are refused. No other target is written, the manual edit survives and neither the journal digest nor model counter changed during offline recovery.

### Negative / recovery cases

- Pair a real edit ID with a different run, session or workspace. The operation must refuse before writing. Restore the original fixture association and inspect history again.
- Inspect an incomplete batch with `workspace-edit recover`. Distinguish confirmed writes from uncertain effects before any subsequent review.

### Pass criteria

- The correct conversation turn can be located after restart and its confirmed edits can be independently reviewed, undone and reapplied with exact bytes.
- A changed file, unrelated run or stale review cannot authorize a second write.

### Fail criteria

- The wrong turn is attributed, preview changes files, unrelated edits are lost, recovery mutates chat history or a new model request is sent.

### Blocked criteria

- The selected model cannot produce the required batch, or the exact grant, private journal, review permission or independent baseline is unavailable.

### Evidence

- Model and client build, masked session and run correlation, redacted tool decision and inverse summaries, before and after file digests, request counts, journal digests and refusal reasons.

### Cleanup

- Review any incomplete effects, stop the fixture client, discard only the private test project, and verify that the control project remains intact.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
