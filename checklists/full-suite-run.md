---
type: "Test Checklist"
title: "Full-suite run"
description: "Soulsteads test plan concept: Full-suite run."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/full-suite-run.md"
---

# Full-suite run

1. Record release/main/website versions.
2. Run [UI-first acceptance 29](../journeys/29-ui-first-acceptance.md) on a fresh supported machine and separately on exact source/candidate; then run journeys 01–28 (group by prerequisite, not blindly in file order). Record blocked lanes, fixture-based vs live provider and physical-device evidence.
3. Run each affected product page independently. Cover [chat routing and ordinary settings](../journeys/30-chat-routing-and-settings.md), [product and suite containers](../journeys/31-container-installation.md), [web controls](../journeys/32-web-ui-controls.md) and [Harness on local models](../journeys/33-harness-workflows.md). Use the [index](../reference/test-index.md) to account for each required variant.
4. Repeat primary actions on mobile and keyboard-only.
5. Complete result summary with time to first reply, time to first Done issue, sign-ins, keys copied, CLI escapes.
6. File defects with severity and evidence. Compare the [run report](../docs/24-recording-a-run.md) against the full plan and list pending and missing records independently.

**Pass:** No P0/P1 open; blocked items have named prerequisites. **Fail:** Any release-gate criterion fails.

## First-use and recovery checks

Repeat these checks on a clean install and the candidate. Use private local fixtures and keep the results with their build IDs. Record any missing dependency separately. These checks supplement the [indexed cases](../reference/test-index.md).

### First workflow

- [ ] In a new Forge home and empty test database, choose **Create workflow**. Type only the ID. Validate, create and run with no overrides. Confirm the first step finishes and its output matches the displayed default. Check the details page for stray text such as `null`.
- [ ] Run the same definition with `{"topic":"January update"}`. Confirm the new run has that value and the first run still has its original output.
- [ ] Import the release-readiness example with replacement off. Preview first. Try malformed parameter JSON, confirm there is no new run, correct it and compare the exact final report with the example.

### Local chat

- [ ] Start a setup-only Messaging workspace before issuing an owner code. If enrollment is required, check for a clear next command, issue the code in private and sign in. Keep codes and keys out of evidence.
- [ ] Configure a 4,096-token alias on a local model. Select it through Harness in Messaging. Ask a short question without an explicit output cap. Confirm one provider dispatch, a completed reply and no stale waiting announcement. Record answer correctness separately.
- [ ] Repeat directly with a 4,096-token output cap. Confirm the request is refused before inference. Do not change credentials.
- [ ] Stop only the disposable Router. Send another prompt and wait for interruption. Check the transcript and accessible status. Restart Router and request a distinctive one-word reply. Reload and verify that it appears once without resending the failed turn.

### Reading and replying in Workspace

- [ ] Fill a direct chat until the history scrolls. From the bottom, send another message. Confirm the whole last line of the answer appears as the working indicator disappears. Immediately type six lines without sending. Check the last reply stays visible. Scroll up, clear the draft and verify the same older message stays in view.
- [ ] Repeat on a phone with the keyboard open. For browser emulation, resize from 390 × 844 to 390 × 520 and back. Record the browser, viewport and whether the keyboard was physical or simulated.

For builds with owner channels, use two browser sessions signed in as the same disposable owner. Record the feature revision separately from the installed release.

- [ ] Create a channel and add five local agents. Post a note containing a distinctive detail. Confirm no agent answers. Use the mention picker to ask one agent about the detail. Check its identity, the quoted request and the answer. Check that a direct chat with that agent does not contain the note.
- [ ] Try one missing member and then five distinct members. Confirm one warning, a disabled Send button and no message request on Enter. Correct the draft to four distinct members and repeat one name. Send once. Expect exactly four attributed replies.
- [ ] Start a quoted draft and switch channels. Change membership from the other session. Return and verify the draft and quote survive, with a chance to review the audience before sending.
- [ ] While the phone shows the latest message and a six-line draft, post from the other session. Verify the new note stays visible. Scroll up, post again and check that reading position holds. Use **Jump to latest** even after the other session has read the replies.
- [ ] Rename, archive, find and restore the channel. Verify the archived view prevents sends, earlier messages remain readable and the restored channel accepts a new note.
- [ ] With a 4,096-token alias, repeat a short question after the estimated input passes 2,048 tokens but leaves room for an answer. Check the automatic output limit fits the remaining space. Repeat with an explicit limit that would exceed the window and check that no provider call occurs.

### Local speech

- [ ] In Voice, install Whisper Tiny.En and Piper Lessac from **Models**. Check the active pair after a reload and play generated speech in **Playground**.
- [ ] Save the generated WAV or use the documented speech API with the same text. Upload it through **Transcribe**. Compare the words with the original, record any substitutions and verify that the downloadable text matches the displayed transcript. Never use personal audio for this fixture.

## Pass criteria

- Every required checklist item is checked with evidence linked.
- Any unchecked item is explicitly marked blocked with owner and next step.
- No P0/P1 failure is hidden by a partial pass.

## Fail criteria

- A required item is unchecked without blocked reason.
- Evidence is missing, stale, or from a different build/baseline.
- A known failure is marked pass without retest evidence.

## Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
