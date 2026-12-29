---
type: "Soulsteads Test Case"
title: "MGR-SETUP-01: Job-first wizard"
description: "Executable Soulsteads test case MGR-SETUP-01."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-01"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 113
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "First-time Manager owner"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-01: Job-first wizard

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

**User job:** Choose outcome before products

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** First-time Manager owner

**Severity:** P1

### Preconditions / fixtures

- New owner on actual released or source Manager, fresh console and documented available job templates.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open fresh Overview and find Setup/job chooser without searching source
2. Compare chat, shared board, scoped action, skills/workflows, release and fleet job choices that actually exist
3. Select one benign job, inspect exact prerequisite checklist, product choices and installed/configured/ready distinctions
4. Cancel once, verify no policy install or resource mutation
5. Resume selected path with a supported product and proceed to preview; identify missing advertised job as target gap


### Expected results

1. Fresh Overview exposes Setup or the documented job entry point.
2. Available job choices are identified; missing advertised choices are recorded as gaps.
3. The selected job identifies actual prerequisites, products and installation/configuration/readiness states.
4. Cancel leaves policy, installations and resources unchanged.
5. The supported path reaches a specific preview; unavailable advertised jobs are not invented.

### Negative / recovery cases

- Cancel the selected job before approval; no policy or installation appears and the chooser remains usable.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Job and prerequisite choices understandable to nondeveloper
- Wizard explains which components and operator approval are needed, honors cancel
- Unsupported job is labeled rather than guessed

### Fail criteria

- Jargon-only setup, advertised recipe missing without explanation, hidden side effect on selecting job, no resumable path
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- First run, job list, prerequisite checklist, cancel inventory comparison and next screen.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
