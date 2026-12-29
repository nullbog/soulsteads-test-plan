---
type: "Soulsteads Test Case"
title: "OPS-DETAIL-03: Observability and diagnostics"
description: "Executable Soulsteads test case OPS-DETAIL-03."
tags: ["soulsteads", "test-case", "26-upgrade-backup-observability", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "OPS-DETAIL-03"
x-soulsteads-source: "journeys/26-upgrade-backup-observability.md"
x-soulsteads-phase: "26-upgrade-backup-observability"
x-soulsteads-order: 166
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["OPS-DETAIL-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager", "Messaging", "Workboard", "Forge", "Gateway", "Model Router"]
x-soulsteads-role: "Operator preparing a sanitized diagnostic handoff for an affected fixture"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# OPS-DETAIL-03: Observability and diagnostics

Source: [journeys/26-upgrade-backup-observability.md](../journeys/26-upgrade-backup-observability.md)

Depends on: [OPS-DETAIL-02](OPS-DETAIL-02.md)

**User job:** Debug failures

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Messaging, Workboard, Forge, Gateway, Model Router

**Role:** Operator preparing a sanitized diagnostic handoff for an affected fixture

**Severity:** P1

### Preconditions / fixtures

- Actual installed build with supported local fixtures; one harmless form error, one stopped fixture service and deterministic local backend error.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record baseline service and visible correlation/object IDs for successful harmless action.
2. Trigger ordinary fixture form validation and compare message with supported diagnostic details.
3. Observe stopped fixture service or known model error; capture exact visible failure and expected remediation.
4. Locate documented logs/diagnostics/metrics/export only where offered and correlate timestamps and object IDs.
5. Restore fixture, perform harmless retry and create local sanitized support summary with build, expected/actual and recovery result.

### Expected results

1. The harmless successful action provides a baseline result and identifiers that can be matched to service evidence.
2. Validation identifies the offending fixture field, and its associated diagnostic provides the supported reason without exposing sensitive context.
3. The unavailable service or model produces an identifiable error and guidance that applies to the observed problem.
4. Available diagnostics link to the actual object and time window. Unsupported exports or metrics are marked separately.
5. After restoration, the valid retry succeeds and the sanitized support summary records build, expected and observed behavior, and recovery outcome.

### Negative / recovery cases

- Stop a single disposable dependency and correlate the visible failure with that operation's object and timestamp. After a documented restart, confirm a harmless retry succeeds and the support summary keeps the failure and recovery separate.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Diagnostics correlate actual UI outcome to exact object and timeframe
- Failure reasons and remediation distinguish unavailable input/service
- Support evidence is useful, sanitized and scope/missing capabilities clear

### Fail criteria

- Sensitive data visible in shareable diagnostic artifact
- Generic/no correlation or diagnostics falsely prove a successful recovery
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Sanitized evidence bundle, timestamped UI/error and recovery, supported diagnostic fields and receipt IDs.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
