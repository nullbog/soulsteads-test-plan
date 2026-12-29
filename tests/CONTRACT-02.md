---
type: "Soulsteads Test Case"
title: "CONTRACT-02: Forge workflow contract"
description: "Executable Soulsteads test case CONTRACT-02."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-02"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 157
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["CONTRACT-01"]
x-soulsteads-evidence: ["api-response", "log", "observed-result"]
x-soulsteads-products: ["Forge"]
x-soulsteads-role: "Workflow operator using the documented local trigger and recovery routes"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-02: Forge workflow contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-01](CONTRACT-01.md)

**User job:** Schedule reliably

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Forge

**Role:** Workflow operator using the documented local trigger and recovery routes

**Severity:** P0

### Preconditions / fixtures

- Actual Forge build, dedicated private disposable PostgreSQL, supported CLI/API and synthetic two-step report workflow with a local benign fail/succeed fixture.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Import the documented workflow and read expected input, steps, and stored definition through the supported interface.
2. Start one scheduled or manually triggered run as documented, observe its execution ID, step progression and report output.
3. Use the local known-failure fixture for a separate run; compare visible failed step, reason and durable run record.
4. Use the documented pause/resume or retry route if supported; record resulting checkpoint/receipt while preserving original failure history.
5. Restart the disposable service and read the previous report by supported command or UI; verify run/receipt IDs and retained report bytes.

### Expected results

1. The stored workflow matches the documented fixture inputs and ordered steps with a recognizable definition identity.
2. The trigger yields one execution ID, visible step progression and report bytes that match the fixture expectation.
3. The failure fixture shows the expected failed step and reason in both the visible status and durable run record.
4. The supported recovery produces identifiable checkpoint or retry evidence while the original failure remains visible.
5. After service restart the prior report opens with matching run and receipt IDs and exact retained bytes.

### Negative / recovery cases

- Run the separate known-failure fixture and use only its documented retry or resume action. The new progress or retry receipt is traceable and the original failed run remains readable with its specific failed step.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Expected run generates deterministic fixture output and traceable receipt.
- Failure and supported recovery states are distinct and persisted.
- Restart preserves report and checkpoint history for the actual run.

### Fail criteria

- Run status/output lost, duplicated unexpectedly or inconsistent between CLI and UI.
- Retry or resume silently rewrites prior failure history or unsupported capability claimed.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Definition/build IDs, run and step statuses, report content/digest, restart readback, exact failure/recovery receipts.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
