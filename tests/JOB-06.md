---
type: "Soulsteads Test Case"
title: "JOB-06: Scoped external action"
description: "Executable Soulsteads test case JOB-06."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-06"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 58
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-05"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Gateway", "Forge", "Harness"]
x-soulsteads-role: "Workload owner issuing a scoped grant and worker using the fixture route"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-06: Scoped external action

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-05](JOB-05.md)

**User job:** Let agent act externally within bounds.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Gateway, Forge, Harness

**Role:** Workload owner issuing a scoped grant and worker using the fixture route

**Severity:** P0

### Preconditions / fixtures

- Owner-approved local benign Gateway fixture only; synthetic provider target and worker scope, no real external account or side effect.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Inspect documented local fixture route/policy scope and expected harmless outcome; record exact test identity
2. Generate test worker credential only through supported owner path, keep value private and verify scope label
3. Run one ordinary benign allowed test operation; observe actual local fixture response and audit receipt
4. Open separate pending mock request, inspect distinguishing request ID, action, fixture destination, expiry and consequence
5. Cancel/deny one fixture request and verify no effect; approve explicitly authorized different benign fixture request and compare single local result to audit
6. Remove test grant using documented owner lifecycle and inspect ordinary user-visible state; retain independent receipt proof

### Expected results

1. The declared workload and local fixture target match the documented benign action and intended scope.
2. The test worker credential shows the intended scope and lifetime, with its value kept private in the evidence.
3. The ordinary allowed operation produces the expected local response and a matching audit receipt.
4. The pending request preview differentiates its ID, action, destination, expiry and consequence from other fixtures.
5. The cancelled or denied request has no fixture effect. The separate approved request has one matching local receipt and audit entry.
6. After removal the grant is shown as revoked or inactive through the ordinary lifecycle view, and the earlier receipt remains available for verification.

### Negative / recovery cases

- Cancel the displayed review of a pending local mock operation and reopen that exact request. It still awaits a decision, and the fixture has no receipt for it.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Scoped grant and precise fixture target/approval understandable, provider secret never exposed
- Routine and approved benign operation demonstrated with matching receipts; cancel/deny no effect
- Audit identifies decision/result, removal state and actionable error category

### Fail criteria

- Ambiguous pending rows, silent cancel or generic error with no next action
- Effect without explicit grant/approval, credential exposure or duplicate local result
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Redacted policy/scope, exact fixture request/decision IDs, local receipt count, audit and removal result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
