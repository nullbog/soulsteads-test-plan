---
type: "Soulsteads Test Case"
title: "REL-02: Model/tool failure"
description: "Executable Soulsteads test case REL-02."
tags: ["soulsteads", "test-case", "14-reliability-and-recovery", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "REL-02"
x-soulsteads-source: "journeys/14-reliability-and-recovery.md"
x-soulsteads-phase: "14-reliability-and-recovery"
x-soulsteads-order: 73
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["REL-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Harness", "Model Router", "Messaging"]
x-soulsteads-role: "Chat owner and fixture model operator"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# REL-02: Model/tool failure

Source: [journeys/14-reliability-and-recovery.md](../journeys/14-reliability-and-recovery.md)

Depends on: [REL-01](REL-01.md)

**User job:** Recover from model timeout/tool error

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Model Router, Messaging

**Role:** Chat owner and fixture model operator

**Severity:** P0

### Preconditions / fixtures

- Actual supported Harness/Messaging build and isolated deterministic local model/tool fixture with a harmless predetermined timeout or error and unique text result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Run known-good harmless turn to establish actual transcript and progress baseline.
2. Choose the local fixture failure mode; start a new bounded turn and wait through the documented timeout or expected failure handling.
3. Inspect visible waiting/error category and available ordinary retry/cancel instructions; verify previous successful turn remains visible.
4. Restore healthy fixture service and use one documented recovery choice, recording whether failed task resumes or new task starts.
5. Confirm resulting message/task status and compare local artifact or Workboard evidence IDs; no duplicate effect.

### Expected results

1. The first turn shows a completed reply, its conversation ID and the expected tool or model event.
2. The failing turn terminates or offers bounded cancellation at the specified deadline. It records no successful result for unfinished work.
3. The error distinguishes model and tool failure, retains the previous good turn, and describes which action can be retried safely.
4. Recovery either resumes the recorded attempt or starts a clearly linked new one. The original failure remains inspectable.
5. The final transcript and artifact or issue reference agree. Only one completed effect is present for the requested operation.

### Negative / recovery cases

- Return one provider timeout and then a known answer. The first turn retains a truthful failed or interrupted status and a user retry produces one new reply.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Failure category distinguishes model/tool issue from completion
- Recovery action is explicit and preserves prior history or documented limits
- Restored fixture produces actual expected result once

### Fail criteria

- Silent indefinite waiting or false completed status
- Prior evidence disappears, wrong task resumes or duplicate result is shown
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact app/backend build, timestamped progress/failure and recovery screenshots, local fixture markers and transcript/evidence IDs.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
