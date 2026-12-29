---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-03: Preflight fit"
description: "Executable Soulsteads test case MGR-ONBOARD-03."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-03"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 103
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-ONBOARD-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Host owner on supported and intentionally unsupported fixtures"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-03: Preflight fit

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-02](MGR-ONBOARD-02.md)

**User job:** Fail early with fix

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Host owner on supported and intentionally unsupported fixtures

**Severity:** P1

### Preconditions / fixtures

- Clean supported normal user session, unsupported arch/glibc or absent user service manager fixture, occupied test port; simulate safely in isolated hosts.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Check documented requirements and known-good host before download
2. Run supported preflight and note platform, home and required tools are accepted
3. Use separate fixture with unavailable user service manager or unsupported platform; observe precise failure and no state written
4. Use fixture with occupied test port; observe reason and proposed non-destructive correction
5. Resolve only that fixture prerequisite or choose documented CLI-only path, retry and verify receipt


### Expected results

1. The host’s OS, architecture, runtime and user-session prerequisites can be compared with the documented requirements.
2. Preflight reports the accepted platform, home and required tools.
3. The unsupported fixture reports the specific blocker and leaves no unexpected state.
4. The occupied port is identified with a non-destructive correction.
5. The corrected or CLI-only path produces its documented receipt without global changes.

### Negative / recovery cases

- Use an unavailable user service manager; preflight names the blocker and leaves no unexpected service, then the documented alternative can be tried.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Preflight communicates exact supported OS/arch/glibc and user session
- Failure occurs before unexpected state or reports exact work already done and safe repair path
- Corrected fixture succeeds without sudo or global host changes

### Fail criteria

- Generic error, unsupported host unexpectedly mutated, busy port silently replaced, or remediation says weaken isolation
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Platform/prerequisite matrix, sanitized console errors and before/after file/service inventory.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
