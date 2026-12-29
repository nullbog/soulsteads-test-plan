---
type: "Soulsteads Test Case"
title: "HARN-BG-04: Preserve a corrected nine-link task across checkpoints"
description: "Executable Soulsteads test case HARN-BG-04."
tags: ["soulsteads", "test-case", "35-harness-background", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-BG-04"
x-soulsteads-source: "journeys/35-harness-background.md"
x-soulsteads-phase: "35-harness-background"
x-soulsteads-order: 285
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture operator and independent reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "provider"], "required_receipts": ["approved-model-destination", "nine-link-fixture", "independent-tool-counts", "checkpoint-and-correction"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "model-runtime"], "variant_is_lane": true}
x-soulsteads-variants: ["local", "provider"]
---

# HARN-BG-04: Preserve a corrected nine-link task across checkpoints

Source: [journeys/35-harness-background.md](../journeys/35-harness-background.md)

**User job:** Continue a detached multi-step task after a correction and repeated context checkpoints, preserving the corrected output without repeating completed tool work.

**Products:** Harness

**Role:** Fixture operator and independent reviewer.

**Human gate:** true (review the model destination, synthetic fixture and bounded cost before starting).

**Automation class:** cli

**Severity:** P1

**Variants:** local, provider

### Preconditions / fixtures

- Use the exact source build and its `tests/fixtures/background_continuity.py` fixture, a fresh private home and disposable synthetic nine-link workspace. Record the fixture revision, Harness binary digest, actual provider/model identity and summary allowance. Set `HARNESS_BASE_URL` to the explicitly approved Chat Completions destination; invoke `python3 tests/fixtures/background_continuity.py --binary /absolute/path/to/soulsteads-harness --model MODEL --summary-tokens 4096`. This fixture defaults to 4096 summary tokens; the ordinary Harness profile default is 1024. Use `--use-key` only for an explicitly authorized endpoint with `HARNESS_API_KEY` supplied privately; do not use a key for the local fixture.
- The hosted variant requires separate destination, data and cost authorization; a missing fixture, unsupported model or lack of approval is blocked, not a hosted pass. Capture independent ordered tool-attempt and checkpoint counts without retaining secret or user data.

### Steps

1. Review the fixture's synthetic inputs, expected corrected result, granted tools, request and summary limits. Preview the selected destination and confirm the output is absent.
2. Launch the real selected model with the documented fixture options and start the detached task. Observe its identity and the linked work before injecting the bounded correction at the fixture's intended boundary.
3. Track the correction's follow-up state and complete the task while collecting checkpoint, model and tool-attempt evidence from the owning journal and controlled fixture.
4. Require at least two validated checkpoints and let the initial task complete. Inspect its original journal prefix and count the actual tool attempts before continuation.
5. Read back the actual final output and compare it byte for byte with the corrected expected result; reconcile the ordered nine-link work and attempt counts against the fixture's independent expectations.
6. Start the fixture's tool-free continuation in a fresh process on the same session. Compare its exact readback, original journal prefix, task/run identity and completed tool effects. Report the exact model, fixture and lane separately.

### Expected results

1. Destination, budget, fixture and expected corrected output are fixed before execution; no preexisting output is mistaken for a result.
2. The worker runs against the selected actual model; the correction is addressed only to the intended live run at an eligible boundary.
3. The follow-up is reported injected only when supported by journal or request evidence, and actual checkpoints and tool attempts are individually counted.
4. At least two validated checkpoints are recorded in the completed first task, with its original journal prefix and ordered tool attempts available for comparison.
5. The actual final output exactly matches the corrected expected result; the nine-link evidence is complete and no completed tool operation was repeated.
6. The fresh continuation uses the same session and a new run, reads back the exact corrected value with zero tool attempts and preserves the original journal prefix and effect counts. Local and hosted records are independent; a scripted fixture response is not a live model pass.

### Negative / recovery cases

- An undelivered correction, fewer than two checkpoints, missing output, repeated tool operation or mismatched result is not a pass. Inspect and retain the bounded failure; do not reconstruct a result or silently rerun effects.

### Pass criteria

- The selected real model preserves the correction through at least two checkpoints and produces the exact verified result without repeating completed tools.

### Fail criteria

- A correction is lost or misattributed, the output is wrong, a completed tool effect repeats, the valid journal is replaced, or a fixture-only result is reported as live inference.

### Blocked criteria

- The named fixture or compatible build, approved actual model, reviewed provider destination, summary budget, required independent counters or reviewer is unavailable.

### Evidence

- Build and fixture identities, model and lane, redacted task/run and follow-up states, checkpoint count and versions, output digest, comparison outcome and ordered operation counts; no secrets, private file contents or provider addresses.

### Cleanup

- Stop only fixture workers and remove the isolated home and synthetic workspace once sanitized evidence is recorded.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
