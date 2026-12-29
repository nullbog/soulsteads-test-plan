---
type: "Soulsteads Test Case"
title: "JOB-07: Shared skill governance"
description: "Executable Soulsteads test case JOB-07."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-07"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 59
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-06"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Skillstore", "Agent Home", "Harness"]
x-soulsteads-role: "Skill author, independent reviewer and Home operator"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-07: Shared skill governance

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-06](JOB-06.md)

**User job:** Review, version, install, and rollback team skills.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Skillstore, Agent Home, Harness

**Role:** Skill author, independent reviewer and Home operator

**Severity:** P0

### Preconditions / fixtures

- Disposable Skillstore stable release (preview separately labeled), benign two text-only skill versions with known digests, separate author/reviewer, test Home and local deterministic task.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Submit skill.
2. Reviewer inspects diff/provenance and approves.
3. Install pinned version into Home.
4. Use in job; rollback bad version.

### Expected results

1. The package enters the submitted state with a version, digest and author provenance.
2. Independent review displays the proposed changes and provenance, and records approval against the exact package digest.
3. The Home import confirms the approved version and digest in the selected worker Home.
4. The benign job uses the selected version. The documented rollback restores the previous reviewed pin and leaves a visible result.

### Negative / recovery cases

- Submit ordinary metadata validation failure to observe understandable feedback without replacing approved version; if documented rollback exists restore previously approved version and rerun same fixture, otherwise record unsupported.

### Pass criteria

- Version/digest/reviewer/receipt/rollback visible.

### Fail criteria

- Skill affects work without provenance or guided install.

### Blocked criteria

- Block missing supported registry, role separation, Home install route or actual runtime; rollback absent on exact build is a separate limitation not an implied pass.

### Evidence

- Version/digests, author/reviewer labels, review receipt, installed artifact readback, observed task and rollback version.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove only fixture skill versions, Home and local runtime after archive.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
