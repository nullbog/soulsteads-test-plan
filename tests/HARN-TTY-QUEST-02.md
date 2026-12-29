---
type: "Soulsteads Test Case"
title: "HARN-TTY-QUEST-02: Keep full-screen question controls bound to their pending attempt"
description: "Executable Soulsteads test case HARN-TTY-QUEST-02."
tags: ["soulsteads", "test-case", "38-harness-route-and-recoverable-controls", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-TTY-QUEST-02"
x-soulsteads-source: "journeys/38-harness-route-and-recoverable-controls.md"
x-soulsteads-phase: "38-harness-route-and-recoverable-controls"
x-soulsteads-order: 307
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Harness operator and independent evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["isolated-fullscreen-pty", "synthetic-question-and-review-queue", "retired-control-evidence"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness"]}
x-soulsteads-variants: ["synthetic"]
---

# HARN-TTY-QUEST-02: Keep full-screen question controls bound to their pending attempt

Source: [journeys/38-harness-route-and-recoverable-controls.md](../journeys/38-harness-route-and-recoverable-controls.md)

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
