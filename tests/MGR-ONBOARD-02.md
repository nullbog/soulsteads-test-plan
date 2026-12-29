---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-02: Install path outcomes"
description: "Executable Soulsteads test case MGR-ONBOARD-02."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-02"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 102
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-ONBOARD-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Host owner using separate disposable install fixtures"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-02: Install path outcomes

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-01](MGR-ONBOARD-01.md)

**User job:** Choose service, CLI-only, Homebrew, package, or source

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** Host owner using separate disposable install fixtures

**Severity:** P0

### Preconditions / fixtures

- Fresh supported Linux account and supported macOS desktop fixture; current public install guide, exact release manifest and CLI path.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Read service, CLI-only, Homebrew, archive and source paths without executing
2. For each, make a table predicting installed executable, started service, state and sign-in outcome
3. Copy the published curl service command and confirm source URL and arguments; record exact displayed variant
4. On separate disposable account run approved service path and inspect receipt and actual local console
5. Run CLI-only path in another fixture and observe no promised service; compare with predicted outcomes


### Expected results

1. Each documented path describes its executable, service and state implications before execution.
2. The prediction table distinguishes service startup, binary-only installation and sign-in for each path.
3. The recorded command matches the displayed official source and arguments.
4. The service receipt and opened console match the selected fixture install.
5. The separate CLI-only fixture has the expected executable and does not claim a running service.

### Negative / recovery cases

- Run CLI-only installation separately and verify that its receipt does not claim a running service or ready console.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Path labels describe binary versus service, source versus release before command
- Service receipt and actual running console correspond to chosen path
- CLI-only produces correct executable without falsely claiming console ready

### Fail criteria

- Website/README paths inconsistent, hidden compile/sudo need, wrong binary or service side effect
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Comparison table, exact command, sanitized receipts and actual service/CLI state for each test lane.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
