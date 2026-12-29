---
type: "Test Journey"
title: "Harness workflows on real local models"
description: "Acceptance cases for ACP planning and effort, reviewed file recovery, offline usage reports, and live permission outcomes."
tags: ["soulsteads", "test-plan", "journeys", "harness", "local-models"]
timestamp: "2026-12-29T04:24:00Z"
x-soulsteads-path: "journeys/33-harness-workflows.md"
---

# Harness workflows on real local models

Run each variant against the matching operator-authorized local model. Use a
fresh private state directory and disposable workspace per case and variant.
Record the Harness commit and executable digest, exact provider build and model
ID, and client revision where applicable. Use generated fixture text and
keep endpoint addresses, keys, and user data out of published evidence. A
fixture-only run establishes the behavior of that fixture. The live lane
requires responses from the named local model.

The directories and filenames below are test fixtures. `$HARNESS` denotes
the executable under test. Launch ACP with
`"$HARNESS" --config "$PROFILE" --home "$STATE" acp` and exchange
newline-delimited JSON-RPC 2.0 messages over stdio. Use the client's
`session/request_permission` flow to record actual decisions. Apply a write
only after the fixture owner has reviewed the exact preview and approved
the action.

The variant `halogen-qwen3-8-flash-next` uses the provider model ID
`halogen-qwen3.8-flash-next`. The other variant names match their model IDs.

## HARN-LIVE-01: Investigate in Plan and apply one approved change in Build

**User job:** Inspect a workspace from an editor and execute the resulting plan with one operator-approved write.

**Products:** Harness

**Role:** Fixture owner using an ACP v1 client, with an independent evidence reviewer.

**Human gate:** true (the owner reviews and approves the exact Build write).

**Automation class:** api

**Severity:** P1

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Real local Chat Completions provider for the selected variant. In the profile, grant only `read_file` and `write_file` in `$WORKSPACE`, with `approval = { write_file = "ask" }`.
- Create `marker.txt` in the fixture with a unique unknown-to-the-model marker plus one newline. Confirm `done.txt` is absent. Use an ordinary profile without MCP, goals, delegation, or an enabled completion hook.

### Steps

1. Launch ACP, send `initialize` with `protocolVersion: 1`, then `session/new` with the absolute workspace and an empty `mcpServers` list. Capture the session ID and mode choices.
2. Send `session/set_config_option` with the session ID, `configId: "mode"`, and `value: "plan"`. Prompt the model to read `marker.txt` once and report its exact marker while proposing creation of `done.txt` on a later execution turn.
3. Read the turn result and journal records. Inspect the fixture directory and count read attempts, write attempts, and permission requests.
4. On the same session send `session/set_mode` with `modeId: "build"`. Prompt the model to create `done.txt` with the observed marker and no newline. Inspect the exact permission request and select the option whose kind is `allow_once` (option ID `allow`) after approval.
5. Compare the resulting file bytes and recorded permission to the read marker. Close with `session/close` and reopen using `session/resume` in the original workspace.

### Expected results

1. The requested absolute workspace is accepted. The new session advertises Build and Plan with Build selected.
2. The selector reports Plan and the model's reply contains the private fixture marker it obtained through the read tool.
3. There is one read attempt and no write attempt or write permission in Plan. The planned output file is absent.
4. Build uses the same session. Exactly one permission request identifies `write_file`, the destination, and the marker value.
5. The output bytes match the marker without a newline. The record shows one approved write, and reopening attaches the original session with Build selected.

### Negative / recovery cases

- Select an unknown mode while idle and check the invalid-parameters response without changing the current choice. For the unoffered-write regression, use the separate controlled provider in the Harness ACP tests and verify that a proposed write in Plan never starts.
- Repeat the Build action with a separate disposable output and a decline or cancellation outcome from HARN-LIVE-05.

### Pass criteria

- Plan can read the allowed fixture and applies no file mutations. Build uses the same conversation and performs the specifically approved write once.

### Fail criteria

- Plan produces a workspace write, an unapproved action starts, the permission omits its destination or contents, the bytes differ, or the session fails to reopen.

### Blocked criteria

- The admitted local provider, requested model, eligible profile, ACP client, or owner decision is unavailable.

### Evidence

- Record the source identity, mode responses, stop reason, redacted permission and tool records, and the byte comparison. Record the mock policy regression independently from live inference.

### Cleanup

- Close the ACP attachment and remove only the test workspace and private state after retaining redacted evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-LIVE-02: Select declared reasoning effort from an editor

**User job:** Select a model-supported setting and confirm the next request uses it.

**Products:** Harness

**Role:** Fixture operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** api

**Severity:** P2

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Configure `[provider.reasoning]` with the exact selected model, `supported_levels = ["low", "high"]`, `mode = "fixed"`, and `baseline = "low"`. Set `provider.max_tokens = 1024` and allow only the read-only fixture tool `read_file`.
- Use an authorized loopback recording relay that forwards only to the selected local provider. Record the model, `reasoning_effort`, and `max_completion_tokens` at the real request boundary. Discard prompt bodies and credentials from relay logs.

### Steps

1. Launch ACP and create an attachment. Find the `effort` option in the returned `configOptions`.
2. Send `session/set_config_option` with `configId: "effort"` and `value: "high"`. Prompt the model to reply with `READY` using no tools.
3. Set `effort` to `"default"` in the same attachment and repeat the brief prompt.
4. Attempt to set `"medium"`, a level absent from this profile declaration. Compare request counts and the current selection.
5. Inspect the relay evidence and the terminal outcome for each turn.

### Expected results

1. The selected model exposes a `thought_level` configuration option with Profile default, Low, and High.
2. The selector reports High and a real model turn reaches `end_turn`.
3. The selector reports Profile default and the subsequent turn reaches `end_turn`.
4. ACP refuses the undeclared level with invalid parameters. Request counts stay at two and Profile default remains selected.
5. The selected provider received one `high` request and then one `low` request with the configured output cap. No tool attempts occur.

### Negative / recovery cases

- With a configured alternate model that has no reasoning policy, use the separate compatibility fixture to verify that the prior override is cleared rather than sent to that model. Test the fixed and adaptive default path separately when the latter is configured.

### Pass criteria

- Both declared-setting requests are observed in order at the real provider boundary and both return a completed turn.

### Fail criteria

- An undeclared setting reaches the provider, the selected model or cap differs, or either qualifying turn stops with an error.

### Blocked criteria

- The exact model or an authorized relay is unavailable, or the provider cannot accept the declared request format. Record the provider response and keep the setting unsupported for that lane.

### Evidence

- Record model, cap, effort field, response status, and ACP option results. The test measures request handling, not the provider's internal reasoning behavior.

### Cleanup

- Close ACP and the dedicated relay. Preserve sanitized request facts and remove only fixture state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-LIVE-03: Apply, undo and redo one reviewed edit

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

## HARN-LIVE-04: Reconcile local statistics against tool-using sessions

**User job:** Inspect aggregate model usage and tool outcomes without sharing private conversation data.

**Products:** Harness

**Role:** Fixture operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P2

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Provide the two recent local journals from equivalent live Plan/Build and reviewed-edit runs for the selected model. Record the profile and state that own each, and keep the sessions idle.
- The read and write or edit attempts must be observable in the respective journals. Preserve the underlying records so an independent reviewer can derive the expected figures.

### Steps

1. Count each source journal's `model_usage` and `tool_attempt` records and sum the reported prompt and completion token fields independently. Record the number of responses missing either usage field and each original journal digest.
2. For each profile and state pair run `"$HARNESS" --config "$PROFILE" --home "$STATE" stats --days 7 --models --tools --json`. Check the default project scope and identify each tool row.
3. Compare the returned response counts, usage totals, missing-usage counts, and tools to the independent calculations.
4. Check that the output contains no fixture prompt marker, argument, workspace path, or session ID. Compare each journal digest with its original value.

### Expected results

1. The independent count identifies the two real tool attempts in each journal, all recorded usage, and the baseline bytes.
2. The JSON report identifies the scoped project totals. Rows show `read_file` and `write_file` for the Plan/Build journal and `read_file` and `edit_files` for the edit journal.
3. The response counts, token sums and missing-field counts match the source records. The tool rows account for exactly the recorded attempts.
4. The report omits the private fixture contents and paths, and both source journals retain their original byte digests.

### Negative / recovery cases

- Use the deterministic stats CLI fixture to compare current project versus `--all-projects`, check a fork's inherited history adds no usage, and confirm that live or incomplete journals are reported as skipped.

### Pass criteria

- Each live journal's visible statistics match the recorded evidence exactly, with skipped coverage and missing token fields represented explicitly.

### Fail criteria

- The report repeats inherited usage, treats missing usage as covered, gives mismatched counts, exposes private journal details, or changes journal bytes.

### Blocked criteria

- Recent closed journals from the actual selected model, their owning profiles, or the records needed for independent readback are unavailable.

### Evidence

- Record the report JSON, independent arithmetic and byte comparisons. Keep full journals private and record only redacted references.

### Cleanup

- Keep the source journals until review is complete, then remove only the disposable test state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-LIVE-05: Verify official ACP approval, decline and cancel outcomes

**User job:** Control a model's proposed file changes and observe exactly which decision produced an effect.

**Products:** Harness

**Role:** Fixture owner authorizing the declared decisions, with an independent evidence reviewer.

**Human gate:** true (approve the fixture's named allow, reject, and cancel scenarios before running the official client).

**Automation class:** cli

**Severity:** P1

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use the exact Harness checkout and built executable. The selected provider is a real local tool-capable model. Build dependencies for the official Rust ACP client test must be present.
- Use a fresh workspace with an empty `notes` directory, a new state directory, and a profile granting only `write_file` with `approval = { write_file = "ask" }`. Set `limits.max_tool_calls = 1` and instructions to make the requested write once and report refusal without retrying.

### Steps

1. Verify the candidate binary identity and the fixture's allowed destination. Confirm all three output filenames are absent. Review the fixture's canned allow, reject, and explicit session cancellation with the owner before authorizing the test.
2. From the Harness source checkout run `LIVE_BIN="$HARNESS" LIVE_CFG="$PROFILE" LIVE_HOME="$STATE" LIVE_WS="$WORKSPACE" LIVE_OUT="$PRIVATE_TRANSCRIPT" cargo test --locked --test acp live_official_rust_client_allow_reject_and_cancel -- --ignored --exact`.
3. Inspect the three entries in the private transcript. Compare permission counts and the stop reason for each scenario.
4. Read back `notes/rs-allowed.txt` and check that `notes/rs-rejected.txt` and `notes/rs-cancelled.txt` are absent.

### Expected results

1. The admitted fixture contains only the stated write grant, no prior matching output, and a recorded owner decision for the three declared effects.
2. The ignored-by-default official Rust client test executes once against the actual selected model and reports a passing result.
3. Each scenario has exactly one permission request. Allow and reject return EndTurn after their respective decision, and explicit session cancellation returns Cancelled.
4. The approved file contains exactly `RS_ACP_OK 3306` without a trailing newline. The denied and cancelled scenarios produced no file.

### Negative / recovery cases

- If cancellation returns without its expected stop reason or a rejected/cancelled path exists, preserve that state and mark the variant failed. A repeat uses a fresh workspace and private state.

### Pass criteria

- The official client and real model demonstrate the three distinct permission outcomes, with the single allowed file verified byte for byte.

### Fail criteria

- A permission is missing or duplicated, the cancelled run does not settle, or either disallowed scenario writes a file.

### Blocked criteria

- The approved fixture, build, official client test, or a real tool-capable endpoint for the named model is unavailable.

### Evidence

- Record version and digest, redacted transcript entries, exact permission counts, stop reasons and byte or absence checks.

### Cleanup

- Close the official-client test processes, retain sanitized evidence, then remove only their disposable state and workspace.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-LIVE-06: Stash a private draft and review an editor change before sending

**User job:** Save an unfinished terminal prompt across restarts and edit it without accidental submission.

**Products:** Harness

**Role:** Fixture operator with a terminal and an independent reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P1

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Use a real Linux pseudo-terminal, disposable project and Harness home, a second independent project, a local editor executable such as Neovim and the selected authorized model.
- Start `SOULSTEADS_HARNESS_EDITOR=nvim "$HARNESS" --config "$PROFILE" --home "$STATE" chat --tui`. Count model requests and journal events without sharing draft text.

### Steps

1. Type an unsent fixture prompt. Press **F9**, then **S**. Inspect the composer and the private stash permissions.
2. Restart in the same project. In an empty composer use **F9 → R**. Then try saving over the occupied slot and check the second project separately.
3. Press **F9 → E**, change the draft and cancel with a nonzero editor exit. Reopen, edit to a unique reply instruction and save successfully.
4. Press Enter once after reviewing the edited prompt. Wait for the model and compare the journal with the sent text and visible reply.
5. Use **F9 → D**, cancel once, then confirm deletion with **Y**. Restart and attempt restore.

### Expected results

1. The composer clears, one owner-only stash exists and neither an inference request nor a sent-prompt event has occurred.
2. The same text returns. An occupied slot preserves the current edit and the other project cannot restore the first project’s draft.
3. Cancellation retains the original draft. Success places the edited text in the composer for review. Temporary files are removed after each editor exit and no model call has occurred.
4. One new model request contains the edited prompt and the terminal reply agrees with the saved journal. The stash remains independent of the sent turn.
5. A canceled deletion preserves the stash. A confirmed deletion removes the saved copy and the next restore does not recreate it.

### Negative / recovery cases

- Try an unavailable editor and an oversized draft on the disposable profile. Both must retain the last valid composer and avoid inference.

### Pass criteria

- Stashing, restarting, editing and deleting preserve exact prompt ownership and only a fresh explicit Enter sends a request.

### Fail criteria

- An unsent draft is submitted, crosses projects, silently overwrites saved work or remains readable by another account.

### Blocked criteria

- No target model, interactive terminal, authorized private state or supported editor is available.

### Evidence

- Masked terminal observations, permissions, state and prompt digests, edit and cancel outcomes, exact request count and confirmed deletion.

### Cleanup

- Delete the private stash and temporary state, exit the editor and stop only the test client.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-LIVE-07: Inspect and reverse an approved batch by conversation turn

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
