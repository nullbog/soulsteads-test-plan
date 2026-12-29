---
type: "Soulsteads Test Case"
title: "REL-01: Service down and stale state"
description: "Executable Soulsteads test case REL-01."
tags: ["soulsteads", "test-case", "14-reliability-and-recovery", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "REL-01"
x-soulsteads-source: "journeys/14-reliability-and-recovery.md"
x-soulsteads-phase: "14-reliability-and-recovery"
x-soulsteads-order: 72
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager and selected native service"]
x-soulsteads-role: "Operator watching a registered test service"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# REL-01: Service down and stale state

Source: [journeys/14-reliability-and-recovery.md](../journeys/14-reliability-and-recovery.md)

**User job:** Know what is broken and what is safe

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager and selected native service

**Role:** Operator watching a registered test service

**Severity:** P0

### Preconditions / fixtures

- Actual supported local Workboard/Forge/Gateway/Router and optional Manager; known benign fixture record and explicit permission to pause only test service.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record native product state and corresponding Manager observation for one unique fixture record.
2. Stop one disposable service by documented owner control; monitor ordinary native UI and Manager observation through expected refresh interval.
3. Verify unavailable or stale status and last successful observation are distinguished from empty/healthy state.
4. Restore service using its supported lifecycle path; re-open same object and verify original data and outstanding task state.
5. Complete the harmless task once and compare receipt/state against baseline; repeat in independent lanes for each supported service.

### Expected results

1. The record ID and native state are captured alongside the matching Manager resource and last observation time.
2. The selected service stops. Its native operation becomes unavailable and Manager reflects the change by the documented refresh deadline.
3. The last known state has a visible age or stale label. An unavailable service is never represented as an empty, current result.
4. The original ID resolves again with the same contents, pending action and prior evidence.
5. Each service lane ends with one new receipt for the completed action and no unexplained change to the baseline record.

### Negative / recovery cases

- Refresh during a controlled outage. The previous reading is marked unavailable or stale until the restored service produces a newer observation.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Unavailable, stale and empty states clearly distinguishable
- Recovered status and native record match same object/instance
- No duplicate completion or silent loss; unsupported monitoring labeled

### Fail criteria

- Stale data remains labelled current or healthy without explanation
- Recovery duplicates work, loses record, or requires undocumented unsafe action
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-service actual before/outage/recovery UI, last-observed timestamps, record and receipt IDs, service lifecycle evidence.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
