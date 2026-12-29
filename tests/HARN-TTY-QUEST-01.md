---
type: "Soulsteads Test Case"
title: "HARN-TTY-QUEST-01: Answer a numbered full-screen question with separate file approval"
description: "Executable Soulsteads test case HARN-TTY-QUEST-01."
tags: ["soulsteads", "test-case", "38-harness-route-and-recoverable-controls", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-TTY-QUEST-01"
x-soulsteads-source: "journeys/38-harness-route-and-recoverable-controls.md"
x-soulsteads-phase: "38-harness-route-and-recoverable-controls"
x-soulsteads-order: 306
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Harness operator and independent evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model-route", "isolated-fullscreen-pty", "separate-question-and-file-approval"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "model-runtime"], "variant_model": {"qwen38": "qwen38", "qwen4": "qwen4", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen38", "qwen4", "halogen-qwen3-8-flash-next"]
---

# HARN-TTY-QUEST-01: Answer a numbered full-screen question with separate file approval

Source: [journeys/38-harness-route-and-recoverable-controls.md](../journeys/38-harness-route-and-recoverable-controls.md)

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
