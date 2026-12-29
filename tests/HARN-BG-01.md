---
type: "Soulsteads Test Case"
title: "HARN-BG-01: Detach, observe and retrieve a native task"
description: "Executable Soulsteads test case HARN-BG-01."
tags: ["soulsteads", "test-case", "35-harness-background", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-BG-01"
x-soulsteads-source: "journeys/35-harness-background.md"
x-soulsteads-phase: "35-harness-background"
x-soulsteads-order: 282
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture operator and independent evidence reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "provider"], "required_receipts": ["approved-model-destination", "private-harness-home", "delay-control", "held-handoff-control", "journal-and-result"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "model-runtime"], "variant_is_lane": true}
x-soulsteads-variants: ["local", "provider"]
---

# HARN-BG-01: Detach, observe and retrieve a native task

Source: [journeys/35-harness-background.md](../journeys/35-harness-background.md)

**User job:** Start a bounded task, close the launcher and inspect the actual outcome later without exposing its prompt in ordinary status.

**Products:** Harness

**Role:** Fixture operator and independent evidence reviewer.

**Human gate:** true (review the exact provider destination, disposable data and budget before requests).

**Automation class:** cli

**Severity:** P1

**Variants:** local, provider

### Preconditions / fixtures

- Prepare an isolated native Harness profile and private home with a controlled model destination, a harmless synthetic input and a bounded read-only task. Record grants, model, deadline, read timeout, and request/token limits. Use the same configuration, account and home throughout.
- A controlled delay relay or local protocol fixture is available for an independent wait-expiry control; it must not send actual user data or turn an unresponsive provider into a passing model result.

### Steps

1. Preview the selected destination and capabilities offline, then submit the synthetic prompt over standard input with `background start` and a non-sensitive label. Record the task ID and launch status.
2. Close the launcher and inspect `background list`, ordinary `status` and `wait --follow` from a new terminal using the same home. In the held control, let a short viewer wait expire before releasing the request.
3. Inspect the recorded session and run IDs, phases, model responses, usage reports and tool attempts. Compare ordinary status and list with private review/result views without publishing their contents.
4. Wait for terminal completion, retrieve `status --result` and read the owning session journal and actual fixture result. Compare the reported terminal status to the actual result and tool effects.
5. In a separate controlled oversized-reply run, compare bounded terminal-safe result and `result_truncated` with the complete private journal.
6. Reopen the home from a fresh process, inspect the same task and identify each model and evidence source; separate actual-model results from controlled fixture outcomes.

### Expected results

1. The preview shows the intended destination and effective grants without a provider request. `accepted` confirms the detached worker claimed its lease. For `unconfirmed`, the operator inspects the returned ID before submitting another task.
2. The worker continues after its launcher closes; list/status identify the task. A viewer timeout reports `wait_expired` without cancelling the still-active worker, and followed updates are separate observations.
3. Progress and accounting match the journal; ordinary list/status omit prompts, review details and replies, and missing usage is not treated as zero.
4. Terminal status and actual output or effects agree. A successful status lookup alone is not evidence of task completion or correctness.
5. Oversized result output is terminal-safe, bounded and marked truncated while the original remains in the private journal.
6. The same task remains inspectable after reconnecting; real and synthetic provider observations are distinctly identified.

### Negative / recovery cases

- Use a wrong home or task ID and confirm it cannot disclose another task. After an expired viewer wait, reconnect and finish the original run; do not start a duplicate.
- Use separate controls for a held launch-input reader, a held acknowledgement and a complete handoff with late readiness. The shared five-second handshake expires with the original ID and recovery guidance. Incomplete handoff causes zero dispatch. After a complete handoff, the worker can finish once under the same ID even after its acknowledgement reader closes. An initially absent receipt does not justify a duplicate launch.

### Pass criteria

- Detached lifecycle, privacy, wait expiry, terminal result and journal reconciliation are separately observed with the real model and bounded controls.

### Fail criteria

- A viewer exit cancels the worker, ordinary status leaks private content, a timed-out wait is represented as completion, or result and journal disagree.

### Blocked criteria

- Approved destination, private home, controlled delay, model, fixture or reviewer is unavailable. Hosted authorization is not presumed.

### Evidence

- Build and model identities, redacted task/run IDs, commands, state transitions, usage counts, result length and fixture digest; no prompts, keys, private paths or raw journals.

### Cleanup

- Stop only the test worker and relay, revoke disposable access as applicable and remove the isolated workspace and home after retaining sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
