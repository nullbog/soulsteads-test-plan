---
type: "Soulsteads Test Case"
title: "MGR-SETUP-02: Read-only detection"
description: "Executable Soulsteads test case MGR-SETUP-02."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-02"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 114
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Local owner reviewing synthetic discovery findings"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-02: Read-only detection

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-01](MGR-SETUP-01.md)

**User job:** Detect existing tools safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Local owner reviewing synthetic discovery findings

**Severity:** P0

### Preconditions / fixtures

- Local disposable host with known test fixtures: one supported agent CLI, one enrolled service, one missing component and one explicit fixture profile.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open documented inventory/discovery view without submitting change
2. Compare visible findings against known fixture binaries/resources, recording observed vs unknown
3. Select one proposed supported enrollment, inspect exact resource and owner action needed
4. Skip or cancel another finding; verify no policy change, service action or credential discovery
5. Approve one test enrollment and refresh; confirm only selected resource added and genuine observed status


### Expected results

1. The discovery view opens without a change being submitted.
2. Findings match fixture evidence and distinguish observed from unknown.
3. The proposal names the exact resource and required owner action.
4. Skipping or canceling leaves policy, services and credentials untouched.
5. Only the approved resource is enrolled and its refreshed status reflects observation.

### Negative / recovery cases

- Skip one discovery proposal and refresh; its resource is not enrolled and no service or credential changes occur.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Read-only discovery results qualify observed/unknown rather than claiming ready
- Preview and selection name exact fixture resource; skip/cancel no-op
- Enrollment adds only approved record with clear next step

### Fail criteria

- Hidden automatic installs, discovered secrets, wrong/missing profile asserted, broad permission implied
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Known fixture inventory, read-only findings, before/after exact resource list and skip receipt.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
