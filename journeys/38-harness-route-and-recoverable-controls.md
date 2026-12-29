---
type: "Test Journey"
title: "Harness route checks, named children and recoverable controls"
description: "Qualify Harness route diagnostics, scoped named children, recoverable editor removal and full-screen questions."
tags: ["soulsteads", "test-plan", "journeys", "harness-route-and-controls"]
timestamp: "2026-12-29T08:47:00Z"
x-soulsteads-path: "journeys/38-harness-route-and-recoverable-controls.md"
---

# Harness route checks, named children and recoverable controls

Use disposable Harness homes and workspaces. Keep offline diagnostics, synthetic provider tests, live inference, and editor protocol behavior in separate run records. Record the exact Harness revision and selected variant before marking a result. The `halogen-qwen3-8-flash-next` variant maps to provider model ID `halogen-qwen3.8-flash-next`. Use a [scoped run record](../docs/24-recording-a-run.md) for each case.

### Retained observations

| Observation | Recorded evidence and scope |
| --- | --- |
| Doctor | `harness-doctor-live.log` records qwen38, qwen4 and Halogen matching synthetic text, SSE and tool selection. qwen4 also matched the image; qwen38 and Halogen returned HTTP 400 for it. No probe executed a tool or created its specified home. These observations apply to the tested builds and routes. |
| Roles and child activity | `harness-delegation-2874f5e.log` records the scoped role, lifecycle, inspection and CLI correction fixtures for Harness `2874f5e`. The tests use synthetic providers or local journal fixtures. |
| ACP removal | `acp-delete.log` and `acp-delete-all.log` record the ACP fixture suites for recoverable removal, including capability, exact ownership, busy/unresolved state and restore. |
| Full-screen questions | `terminal-questions-pt2-qwen38.log`, `terminal-questions-pt2-qwen4.log` and `terminal-questions-pt2-halogen-qwen3.8-flash-next.log` record a real local turn per route. Selecting option 2 led to the exact label in the proposed file and the separately denied write was absent. `terminal-questions-all.log` covers the synthetic terminal controls separately. |

## HARN-DOCTOR-01: Check local readiness without dispatching or revealing private configuration

**User job:** Determine whether the selected profile can start and which local approvals it would use.

**Products:** Harness

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** offline

### Preconditions / fixtures

- A credentialless procedure, private marker config, counted synthetic endpoint, two workspaces and an initially absent home.

### Steps

1. Run `soulsteads-harness --config agent.toml --home ABSENT doctor` and repeat with `--json`. Compare the selected adapter, model, HTTP(S) origin, availability and versioned checks with the fixture.
2. Use unique markers in the URL path, credential configuration, instructions, workspace path, command arguments and MCP settings. Compare both reports with the input markers and the call counter.
3. Set different effective approvals on built-in tools, including a live-gated question tool. Use an unavailable workspace, invalid config and missing credential in separate trials.
4. Repeat with a provider process that deliberately fails immediately if contacted. Compare the approved workspace override with an unavailable override while watching the home path.

### Expected results

1. The two forms agree on the selected route and readiness. Provider traffic stays at zero, the absent home stays absent and the existing home is unchanged.
2. The report omits private markers, states whether a configured credential is available, and leaves MCP servers unchecked. Commands and integrations never run.
3. Approval entries reflect the selected profile and surface requirements. Unavailable inputs produce stable redacted diagnostics and nonzero status with zero dispatch.
4. The valid override changes local readiness only, and the unavailable override is reported by its fixed code. The process receives zero connections and neither override creates state.

### Negative / recovery cases

- Repeat using an origin containing credentials, a query or a fragment. Verify the report hides the unsafe origin and records no request.

### Pass criteria

- Compare route selection, local approval and readiness with both reports. Verify every redaction marker is absent and request and home counters stay at zero.

### Fail criteria

- Readiness misidentifies the route or approval, exposes a marker or changes local or provider state.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Selected revision, output, exit statuses, request count, private-marker scan and before/after home checks.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-DOCTOR-02: Probe the exact approved local model and distinguish feature results

**User job:** Check whether the exact provider and model can serve basic inference, SSE, a function selection and a synthetic image.

**Products:** Harness

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P1

**Variants:** qwen38, qwen4, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- An exactly mapped and explicitly approved local model and endpoint, disposable profile, request counters and an effect sentinel. Use only the generated diagnostic prompt and PNG.

### Steps

1. Run `doctor --live --json` using the selected approved profile and a missing disposable home. Capture the matching synthetic text result and request count.
2. Run `doctor --live streaming,tools,vision --json` and retain each probe result and exit status. Count requests independently and check that no custom wire-body property reaches the endpoint.
3. Compare results with the retained observation for this exact route. Repeat a failing feature alone if the route returns a different result and keep both outcomes.
4. For one probe compare a deliberately mismatched response, HTTP failure or adapter limitation using a separate counted synthetic peer. Compare stderr and JSON to the planted response marker.

### Expected results

1. At most one bounded text request reaches the selected provider. The report identifies the observation without printing provider response text. The home stays absent.
2. There is at most one request per requested feature. Streaming requires decoded SSE and the tools check recognizes the synthetic function without executing it.
3. The retained run matched streaming and tool selection on all three routes. qwen4 matched the image. The qwen38 and Halogen runs recorded an HTTP 400 provider error for vision. A new observation is recorded for its own build and route.
4. The report labels the fixture failure by category, omits raw response content and makes no automatic retry.

### Negative / recovery cases

- Record unsupported, provider error and unexpected reply separately. An unavailable route blocks that variant. Never use another model as its evidence.

### Pass criteria

- The exact selected model returns independently observed evidence for each requested feature, with any recorded failure attributed to its own probe.

### Fail criteria

- A report treats a provider failure as a matching observation, claims SSE without decoded stream evidence, executes a function or sends non-diagnostic input.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Exact model and Harness revision, private approval reference, redacted feature results, provider request counts, exit statuses and zero effect/home creation.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-ROLE-01: Delegate to a named role with fewer tools and a shared reservation

**User job:** Reuse operator-defined child instructions and tool grants within the parent’s delegation policy.

**Products:** Harness

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** synthetic

### Preconditions / fixtures

- A counted synthetic provider, disposable parent/child homes, one default child configuration, one named role and invalid-profile variants.

### Steps

1. Define an audit role with `list_dir` only and a default child that also allows `write_file`. Examine the parent’s `delegate` schema and submit an unknown role then the valid name.
2. In the child, request a denied write and an allowed directory read, finish the reply, then inspect the result and child metadata with `children`. Attempt delegation a second time in the same parent session.
3. Change the grants after the original run and inspect the original child. Check separate profiles defining an unknown field, extra tool, duplicate tool or reserved name.
4. Run a default child in a fresh parent session using the same fixture and compare its tool schema with that of the named audit child.

### Expected results

1. Only operator-defined role names are offered. The unknown role uses no child request or reservation. The selected child receives its own instructions, the parent route and only its declared tool.
2. The write stays absent. The read is observed inside the child workspace. Start and result evidence record the selected role and original scoped attempt. The second delegation never starts another child.
3. Identity resolution refuses changed policy. Invalid profiles fail during validation. The default child and the separate group reviewer retain their own behavior.
4. Omitting role uses the default instructions and established grants. The named schema admits the smaller operator-chosen subset and shares the same lifetime reservation rules.

### Negative / recovery cases

- Use a valid-looking child reference from a different parent session and ensure it cannot resolve under this session.

### Pass criteria

- The selected profile, wire request, permitted read, denied write, journal correlation and reservation agree with independent results.

### Fail criteria

- A missing or foreign role dispatches work, a child gains a larger grant, or a second child claims the same reservation.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Parent and child request counts, tool schema, scoped IDs, role and tool metadata, denial and artifact checks.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-ROLE-02: Observe a named child and deliver a correction to its exact live handle

**User job:** Review child progress or steer work in flight while preserving ownership and the shared budget.

**Products:** Harness

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** synthetic

### Preconditions / fixtures

- A held synthetic child with one auditable tool effect, foreign session/handle, request counters and a process-loss boundary.

### Steps

1. Start a named child with `child_start` and hold its provider. Read `child_status` and use a short `child_wait`. Compare role, pending state and activity with the fixture.
2. Use `steer --child` with the owning parent session and exact live handle. Try another session, another handle and a second correction after termination. Check the next child request and the steering receipt.
3. Release the child, join and inspect its bounded result with `children`. In a separate run interrupt a pending child and inspect after process loss.
4. During a separate held run, submit a correction before the child reaches its next checkpoint. Watch the parent and child request boundaries and read the correction receipt after release.

### Expected results

1. The handle reports the selected role and live model-reply, tool-attempt and tool-result counts. A timeout reports pending. Parent stream events carry no child transcript or tool output.
2. Only the intended live child receives the scoped correction at its supported checkpoint. The receipt distinguishes enqueue and applied outcomes. Foreign and terminal targets are rejected.
3. Terminal counts match completed model and tool activity, the result and artifact belong to the same child, and interruption preserves durable charges and refusal to replay uncertain effects.
4. An enqueued correction provides no applied claim until the child consumes it at its checkpoint. The parent and any sibling receive no substituted text.

### Negative / recovery cases

- Try a mismatched role or attempt in a copied journal, a changed policy and a missing child. Inspection must not attach the requested child to that evidence or dispatch a recovery run.

### Pass criteria

- The reports follow the fixture counts, the correction reaches its exact child, and process loss leaves independent evidence available for read-only inspection.

### Fail criteria

- The handle reports another child’s progress, exposes child content through the event counter, treats an enqueue as applied or resumes an uncertain effect.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Live and terminal activity, masked parent/child/handle and attempt IDs, correction receipt, request counts and effect evidence.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-ACP-REMOVE-01: Recover an ACP session after an authorized idle removal

**User job:** Remove an idle session from the editor list and restore the original reviewed session when needed.

**Products:** Harness, ACP

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** synthetic

### Preconditions / fixtures

- An initialized synthetic ACP client, two owned sessions, a foreign session, an active prompt, an unresolved review and before/after byte hashes.

### Steps

1. Start a disposable ACP peer and inspect initialization capabilities. Create two sessions with distinct associated project directories and leave the target idle. Send the advertised session deletion request.
2. Try the archived session through normal ACP and CLI selection. Restore it with the supported CLI session command and then load it again.
3. Retry with a foreign ID, wrong project scope, held turn and unresolved review. Inspect session bytes and counts afterwards.
4. Start another ACP peer with a configured goal session. Inspect its advertised capability and issue `session/delete` for the fixture ID.

### Expected results

1. The peer advertises deletion and archives only the owned idle target. Ordinary listing omits it. The sibling stays available and the archived reviewed journal bytes are preserved.
2. The archived ID stays unavailable to ordinary load until explicit restore. Restoring makes the same ID and reviewed transcript available. Archive and restore dispatch no inference.
3. Foreign or unavailable scopes and busy/unresolved work are refused. Existing state, active review and other journals are preserved.
4. Goal-configured sessions do not advertise removal. The request is unavailable and leaves the original session state intact.

### Negative / recovery cases

- Exercise repeated removal and process restart. Use the read-only archive state to distinguish an already removed target from a failed request.

### Pass criteria

- The advertised action archives the exact idle session and preserves bytes. Explicit restore recovers the same session, and the independent unsafe scopes are refused.

### Fail criteria

- Deletion erases history, targets another session, cancels active work, affects an unresolved review or starts inference.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Capability and method results, scoped identifiers, before/after journal hashes, active review, archive/restore readback and model counts.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-TTY-QUEST-01: Answer a numbered full-screen question with separate file approval

**User job:** Clarify a task in full-screen chat while independently deciding its proposed file change.

**Products:** Harness

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** qwen38, qwen4, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- A disposable PTY, exact approved local route, a question grant, separate file approval policy and unique option labels.

### Steps

1. Open `chat --tui` in an isolated PTY with explicit `ask_operator` and a separately gated `write_file`. Give the agent a new pair of labels, in order. Observe the numbered question and press 2.
2. Inspect the distinct file review and decline it. Compare the proposed bytes, approval decision, file absence and provider completion in the same session.
3. After the turn settles, inspect the question result, file decision and final state in the original journal.
4. From the restored composer send a harmless follow-up in the same run context and check the original choice and file status remain accounted for.

### Expected results

1. The question presents the two labels and retires after one answer. The correlated tool result records only the selected option and the model proposes that exact label.
2. The independent file review shows the exact selected bytes. The denial is recorded and no file is created. The turn can settle without retrying the denied effect.
3. The recorded choice and file denial belong to separate attempts in that session. The final journal and workspace agree with the visible outcome.
4. The next prompt uses the established session, the recorded question is retired and no denied write is replayed.

### Negative / recovery cases

- On each live route record only the exact answered choice and denied file observation exercised. Keep cancellation, stale answer and queue evidence scoped to the synthetic run.

### Pass criteria

- Option 2 is the exact proposed value and the independently denied file is absent on the selected route.

### Fail criteria

- The terminal answer selects the wrong label, resolves the file approval itself or lets the denied effect run.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Harness revision, terminal and route variant, masked attempt IDs, exact option and proposed bytes, denial entry and file absence.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-TTY-QUEST-02: Keep full-screen question controls bound to their pending attempt

**User job:** Decline a question or recover from stale input without resolving a separate review.

**Products:** Harness

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** synthetic

### Preconditions / fixtures

- A local synthetic provider, a disposable PTY, an instrumented question attempt and a held file approval.

### Steps

1. Open a question in a disposable PTY and enter an invalid number before pressing Escape. Read the tool result and return to the composer.
2. Queue a question with a separate file review and resolve each independently. Repeat with option text carrying terminal control characters.
3. Cancel a held turn or leave the question screen. Send the retired control again and inspect the next prompt.
4. Start full-screen chat without the interactive question grant, using an ordinary writable workspace. Inspect advertised tools and run one ordinary turn.

### Expected results

1. Invalid input preserves the current question. Escape records one decline for the exact attempt and the terminal returns to its normal view.
2. Each reply goes to its own attempt, and terminal control characters are displayed safely. A question answer does not allow the file effect.
3. A retired control cannot answer a later question or revive the original attempt. Cancellation settles through the ordinary run lifecycle.
4. The parent request contains no question tool. An ordinary turn remains available without creating a pending question.

### Negative / recovery cases

- Try an unsupported surface and ensure its behavior agrees with the negotiated tool availability.

### Pass criteria

- The terminal preserves the composer and handles decline, cancellation and separate review with matching attempt evidence.

### Fail criteria

- A retired control is replayed, decline chooses a label, a late action changes another review decision, or an abandoned question traps the terminal.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Terminal capture, Harness revision, masked attempt IDs, retired input outcomes and independent file approvals.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARN-HANDOFF-01: Transfer reviewed session text without leaking local paths

**User job:** Transfer approved conversation text to a new local session while keeping local paths, permissions and prior tool calls private.

**Products:** Harness

**Role:** Fixture operator and independent privacy reviewer.

**Human gate:** true (inspect the exact text and receiving destination before each confirmation).

**Automation class:** cli

**Severity:** P0

**Variants:** standard, symlinked

### Preconditions / fixtures

- Use an exact Harness build, isolated source and destination homes and workspaces, private owner-only output directory, synthetic completed conversation with one harmless tool result, and a controlled loopback model with independent request and effect counters. Use synthetic markers for private paths, titles and credentials. Keep them out of the visible conversation in the successful transfer. No hosted inference is required.
- Run `standard` with ordinary physical temporary paths. Run `symlinked` independently with the temporary root reached through a symlink and, separately, an explicitly supplied `--workspace` symlink to the same physical project. Keep the supplied and resolved paths in a private record. Use the matching Harness checkout to run `cargo test --locked --test session_handoff` with `TMPDIR` set to the selected root.

### Steps

1. Create the completed source session with the controlled fixture, record its session and private journal digest, and record model and tool-effect counters. Inspect `sessions export SESSION --output FILE` without confirmation.
2. Confirm the metadata-only export using its displayed confirmation, inspect the output and permissions, and try to import that metadata-only file into the separate destination.
3. In a fresh output file, preview `sessions export SESSION --output FILE --include-chat`, inspect the exact visible text and sensitive-data warning, then confirm that particular review. Compare its payload against the private source journal and privacy markers.
4. Preview `sessions import FILE` into the destination, inspect the exact receiving agent and canonical project, and test the confirmation against a changed workspace and changed destination profile before restoring the reviewed scope.
5. Confirm the unchanged import. Inspect the new session and private journal, then attempt to use it under another workspace or source home. Compare source bytes and all request and effect counters.
6. Explicitly continue the imported session with one harmless new request. Inspect the controlled model input and counters separately from the transfer.
7. In isolated copies, change the export destination, alter the source session after review, or modify the handoff file after import review. Attempt each old confirmation. Also try symlinked, hard-linked, public-permission and malformed handoff files, a locked or unfinished source, and a torn journal.
8. Put the configured workspace path and its resolved physical path into separate source user turns and repeat metadata-only and `--include-chat` export previews. In the symlinked variant also supply the workspace alias explicitly with `--workspace` and compare its metadata review to the default project.

### Expected results

1. Metadata review is offline and creates no output file. It exposes neither conversation text nor private markers. The baseline records the original session and counters.
2. The private mode-0600 file contains only the handoff format and completed-turn count. Importing it as chat fails. No model or tool request is made.
3. The separate chat review warns about sensitive and misleading content. Its confirmed file contains only the approved completed user/assistant text and excludes private paths, instructions, titles, tool names/results, source session ID, credentials and endpoint.
4. Import review makes no new session and identifies the receiving agent and resolved project. A changed workspace or destination profile refuses the old confirmation without import or dispatch.
5. A distinct session is created in the reviewed destination with imported text recorded as untrusted and no carried tool grants, decisions or effects. Harness refuses a different workspace or home. The original journal bytes and the model and tool counters remain unchanged.
6. Only the deliberate new request contacts the fixture model. The model receives the imported text as untrusted context. No old tool call runs and the original source journal stays unchanged.
7. Each stale, unsafe or malformed case is refused without a new file, imported session, model request or tool effect. The torn source bytes remain unchanged. A fresh review is needed after a legitimate change.
8. Both lexical and resolved workspace strings are absent from metadata reviews and cause `--include-chat` export to be refused with no output file. Explicit `--workspace` alias selection keeps the same canonical project binding and cannot make the alias text exportable.

### Negative / recovery cases

- Preserve and compare private byte snapshots for each refusal. After restoring a valid source, file and destination, obtain a new review. Use only the loopback fixture and synthetic credentials.

### Pass criteria

- For the selected path variant, only the reviewed text reaches the destination. The observed counters confirm zero dispatches during transfer and no replay. Changes to the reviewed scope and attempts to export known local paths are refused.

### Fail criteria

- A path or private marker leaks, a stale review authorizes a changed scope, metadata imports as chat, an export/import dispatches a request or replays a tool, or a refusal changes source bytes.

### Blocked criteria

- The exact build, private separate homes, controlled loopback peer, path-variant fixture, reviewer or independent counters are unavailable.

### Evidence

- Build identity, variant, redacted session relationships, review/refusal outcomes, mode bits, byte digests and request/effect counts. Keep full text, paths, confirmation codes, credentials and raw journals private.

### Cleanup

- Stop only the fixture peer and remove the isolated homes, workspaces, alias and output files after recording sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
