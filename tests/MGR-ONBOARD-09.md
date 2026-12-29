---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-09: Enroll profile or machine"
description: "Executable Soulsteads test case MGR-ONBOARD-09."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-09"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 109
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-ONBOARD-08"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner of local and second synthetic machine fixtures"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-09: Enroll profile or machine

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-08](MGR-ONBOARD-08.md)

**User job:** Expand beyond local console

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Owner of local and second synthetic machine fixtures

**Severity:** P1

### Preconditions / fixtures

- Two authorized disposable hosts with known addresses and one locally enrolled Hermes/OpenClaw profile; supported SSH host identity and scoped fixture role.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Inspect empty Agents/Machines and available enrollment routes
2. Choose approved existing local profile; review machine/resource association before applying
3. Register second host via documented hostname/IP or tailnet host route, confirm exact trusted host identity and authorized scope
4. Inspect both distinct machine/profile records and actual services, explicitly compare observed vs controlled state
5. Disconnect test host and refresh; restore and verify same machine ID, no duplicate


### Expected results

1. Empty views show supported profile and machine enrollment routes.
2. The preview names the selected local profile and its machine/resource association.
3. The remote enrollment records the approved host identity and scope.
4. Distinct records match actual services and distinguish observation from control.
5. Disconnect shows stale or unavailable state; reconnect restores the same machine ID without duplication.

### Negative / recovery cases

- Disconnect the authorized test host; its record becomes stale or unavailable and returns under the same identity after reconnection.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- User knows address, identity, profile kind and scope before enrollment
- Observed and controllable resources separate, no automatic grants
- Offline/stale and recovery visible with stable records

### Fail criteria

- Wrong host/profile, secret shown, unintended access/control, or unobserved treated as ready
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Before/after enroll preview, profile and machine IDs, trust confirmation redacted, offline/restore state.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
