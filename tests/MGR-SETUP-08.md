---
type: "Soulsteads Test Case"
title: "MGR-SETUP-08: Set up skills/workflows/models"
description: "Executable Soulsteads test case MGR-SETUP-08."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-08"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 120
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-07"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager", "Skillstore", "Agent Home", "Forge", "Model Router"]
x-soulsteads-role: "Fixture package reviewer, workflow operator and Router owner"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-08: Set up skills/workflows/models

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-07](MGR-SETUP-07.md)

**User job:** Configure Skillstore/Forge/Router

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager, Skillstore, Agent Home, Forge, Model Router

**Role:** Fixture package reviewer, workflow operator and Router owner

**Severity:** P0

### Preconditions / fixtures

- Actual supported Skillstore registry/Home, Forge dedicated PostgreSQL fixture and Router local model fixture; exact versions/maturity.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Select recipe and inspect required components, package support and per-product setup prerequisites
2. Use documented supported install/configure paths; compare receipt with running native registry/workflow/router views
3. Submit/review harmless skill and verify approved version; install only that fixture version with documented Home path
4. Import/run benign two-step Forge workflow, inspect actual report and status
5. Configure fixture alias through supported Router UI, verify a deterministic real request marker; compare Manager inventory and native readiness


### Expected results

1. The recipe identifies component, package and setup prerequisites.
2. Installed receipts and each running native view are compared without conflating them.
3. The approved skill version is reviewed and installed into the documented fixture Home.
4. The two-step Forge run has an inspectable actual report and terminal status.
5. A real Router request returns the expected marker; Manager inventory and native readiness are distinguished.

### Negative / recovery cases

- Attempt to use an unreviewed fixture skill or unreachable backend; the native product reports its actual blocker rather than a ready result.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- All requested component prerequisites and operator handoffs clear
- Native skill review/version use, real workflow result and actual routed reply demonstrated
- Manager labels missing integration and unsupported UI honestly

### Fail criteria

- Package receipts substitute for real tasks, unapproved skill used, fake run result, wrong route or unsupported integration claimed
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-product first-use evidence: skill digest, run report/ID, alias/marker; Manager status.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
