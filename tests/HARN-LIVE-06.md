---
type: "Soulsteads Test Case"
title: "HARN-LIVE-06: Stash a private draft and review an editor change before sending"
description: "Executable Soulsteads test case HARN-LIVE-06."
tags: ["soulsteads", "test-case", "33-harness-workflows", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-LIVE-06"
x-soulsteads-source: "journeys/33-harness-workflows.md"
x-soulsteads-phase: "33-harness-workflows"
x-soulsteads-order: 268
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture operator with a terminal and an independent reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "interactive-terminal", "private-editor"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "model-runtime"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# HARN-LIVE-06: Stash a private draft and review an editor change before sending

Source: [journeys/33-harness-workflows.md](../journeys/33-harness-workflows.md)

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
