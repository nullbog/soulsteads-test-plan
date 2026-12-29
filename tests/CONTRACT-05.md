---
type: "Soulsteads Test Case"
title: "CONTRACT-05: Router provider contract"
description: "Executable Soulsteads test case CONTRACT-05."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-05"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 160
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["CONTRACT-04"]
x-soulsteads-evidence: ["api-response", "log", "observed-result"]
x-soulsteads-products: ["Model Router"]
x-soulsteads-role: "Operator registering named local endpoint fixtures and caller checking routing"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-05: Router provider contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-04](CONTRACT-04.md)

**User job:** Route models predictably

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Model Router

**Role:** Operator registering named local endpoint fixtures and caller checking routing

**Severity:** P0

### Preconditions / fixtures

- Actual Router build and local deterministic model fixtures with separately documented text/tool/vision capability declarations; no paid provider accounts.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Register supported fixture endpoints through documented UI/configuration; record alias names and expected benign response markers.
2. Send one valid text request to each applicable alias and compare actual response marker with visible route selection.
3. Exercise a normal user-facing request requiring a capability unavailable on the chosen fixture; record documented compatibility error, without probing security boundaries.
4. Observe health/readiness from Router and compare with known fixture availability. Stop one fixture through ordinary local controls.
5. Restore fixture and use the documented route selection or fallback only when explicitly configured; verify next response and visible health state.

### Expected results

1. Registered alias entries identify the intended configured fixtures and the expected response markers are captured separately.
2. Each valid alias request yields its expected real fixture marker and Router attributes it to the matching route.
3. The incompatible operation returns the documented capability error for the selected fixture while keeping routing within configured policy.
4. Observed health agrees with each fixture's availability, including the designated stopped endpoint after a relevant observation.
5. After restore the next request follows documented route or configured fallback behavior and the observed health reflects the recovered fixture.

### Negative / recovery cases

- Select the text-only fixture for a documented operation requiring tools. Router identifies the capability mismatch and the other fixture records no fallback request unless the profile explicitly configures it.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Alias selection maps real fixture response to expected route and capability.
- Capability mismatch yields actionable documented error; no silent route widening.
- Health/fallback status matches actual fixture availability and configured policy.

### Fail criteria

- Opaque failure prevents understanding required capability or route.
- Unexpected provider/route selected or green health status contradicts observed fixture result.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact Router/fixture builds, alias matrix, response markers and route/status screenshots, failure and recovery records.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
