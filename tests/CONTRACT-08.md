---
type: "Soulsteads Test Case"
title: "CONTRACT-08: Manager inventory contract"
description: "Executable Soulsteads test case CONTRACT-08."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-08"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 163
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["CONTRACT-07"]
x-soulsteads-evidence: ["api-response", "log", "observed-result"]
x-soulsteads-products: ["Manager"]
x-soulsteads-role: "Local fleet owner comparing registration status with one fixture native service"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-08: Manager inventory contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

Depends on: [CONTRACT-07](CONTRACT-07.md)

**User job:** Operate suite truthfully

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager

**Role:** Local fleet owner comparing registration status with one fixture native service

**Severity:** P0

### Preconditions / fixtures

- Actual Manager build with one local supported registered native app/service and one deliberately unavailable benign fixture; record release versus source workflow.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Setup/inventory and use normal documented registration to identify exact host/app and status kind; preview configuration before approving fixture-only change.
2. Register working fixture and compare inventory object, visible health and actual native first-use response.
3. Stop only disposable registered service through supported control, or use documented unavailable test fixture; refresh inventory and compare reason/freshness.
4. Restore approved fixture setup/service and verify the same resource identity is retained, its native UI actually responds and status updates.
5. Open application through Manager and normal native sign-in, confirming destination and account boundary; compare status API with displayed state using documented read interface.

### Expected results

1. The preview identifies the exact fixture host, app, status kind and proposed registration before applying the change.
2. The resulting inventory entry matches the registered identity, and the native app independently produces the expected first-use result.
3. After refresh, the unavailable fixture is labeled with its applicable reason and observation freshness.
4. The restored resource keeps its stable identity, returns a real native response and gains an updated observed state.
5. The launch reaches the registered destination and documented native account boundary, and the supported status response agrees with the visible inventory.

### Negative / recovery cases

- Stop the exact disposable service selected in inventory and refresh. The entry shows its unavailable observation and retains the resource ID; restoring the service updates the same entry and the native UI responds.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Inventory and native state correlate to exact registered host/resource.
- Unavailable versus observed/ready states are clearly distinguished, with truthful timestamps.
- Repair preserves resource identity and real app responds; credentials remain private.

### Fail criteria

- Green inventory masks broken app, duplicate resource or misleading ready status.
- Wrong destination, unsupported auto-login claim, or status response inconsistent with UI.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Resource ID, preview and receipt, health/readback and native response before/after recovery, redacted UI capture.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
