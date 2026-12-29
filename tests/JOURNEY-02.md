---
type: "Soulsteads Test Case"
title: "JOURNEY-02: Reviewed skill used in work"
description: "Executable Soulsteads test case JOURNEY-02."
tags: ["soulsteads", "test-case", "10-recovery-privacy-and-release-truth", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOURNEY-02"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "10-recovery-privacy-and-release-truth"
x-soulsteads-order: 39
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOURNEY-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Skillstore", "Home", "Workboard", "Harness"]
x-soulsteads-role: "Skill author, reviewer and worker"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOURNEY-02: Reviewed skill used in work

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

Depends on: [JOURNEY-01](JOURNEY-01.md)

**User job:** Use a reviewed skill in real team work.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Skillstore, Home, Workboard, Harness

**Role:** Skill author, reviewer and worker

**Severity:** P0

### Preconditions / fixtures

- Actual local Skillstore, disposable Home and Workboard fixture with separate author/worker/reviewer, benign checklist skill versions with recorded digests and deterministic local runtime.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Submit/approve skill.
2. Install into worker Home.
3. Worker completes issue using skill.
4. Evidence cites skill version/digest.
5. Reviewer verifies provenance and approves.

### Expected results

1. The registry records the submitted digest, version, submitter and independent approving reviewer. The approved version is available to install.
2. Only the selected worker Home gains the approved files. Its recorded digest matches the registry.
3. The worker's run names the skill and produces the fixture's required output on the selected issue.
4. The evidence contains a resolvable version and digest that match the installed files and the registry record.
5. The reviewer can trace the artifact back to that exact approval and the issue history records their decision.

### Negative / recovery cases

- Leave the candidate revision pending. The worker keeps using the earlier approved digest until a new approval is recorded.
- Submit a second fixture version with one missing required field and observe ordinary validation; retain approved version for successful task, reconcile evidence version/digest against reviewer’s view. If rollback supported, verify previous version separately.

### Pass criteria

- Skill version/reviewer/digest visible in evidence chain.

### Fail criteria

- Skill affects work with no provenance or rollback.

### Blocked criteria

- Block missing supported skill review/install flow, actual workboard/run or independent reviewer. No provenance claim from manifest alone.

### Evidence

- Skill version/digest and reviewer receipt, exact Home file/version readback, issue and execution IDs, produced artifact and independent review evidence.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove fixture Home/skill/issue after recording evidence; stop local runtime.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
