---
type: "Soulsteads Test Case"
title: "SKILL-01: Submit reviewed skill"
description: "Executable Soulsteads test case SKILL-01."
tags: ["soulsteads", "test-case", "05-reviewed-skill-adoption", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SKILL-01"
x-soulsteads-source: "journeys/05-reviewed-skill-adoption.md"
x-soulsteads-phase: "05-reviewed-skill-adoption"
x-soulsteads-order: 22
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HOME-01"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Skillstore"]
x-soulsteads-role: "Worker submitting a package and independent reviewer finding it"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SKILL-01: Submit reviewed skill

Source: [journeys/05-reviewed-skill-adoption.md](../journeys/05-reviewed-skill-adoption.md)

Depends on: [HOME-01](HOME-01.md)

**User job:** Share release-checklist skill with team.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Skillstore

**Role:** Worker submitting a package and independent reviewer finding it

**Severity:** P0

### Preconditions / fixtures

- Actual stable Skillstore and optional separate Rust preview, disposable registry, worker/reviewer identity, harmless synthetic release-checklist package with version/digest.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Initialize empty Skillstore.
2. Sign in as worker.
3. Submit package missing root SKILL.md.
4. Submit valid release-checklist 1.0.0.
5. Sign in as reviewer and find pending item.

### Expected results

1. The initialized Skillstore opens an empty catalog and offers the documented first submission path.
2. The worker is signed in with a visible role that can submit packages for review.
3. The malformed package is refused with the root SKILL.md requirement, without a pending release.
4. The valid package is accepted as pending under release-checklist version 1.0.0.
5. The signed-in reviewer can find that exact package and version in the pending queue.

### Negative / recovery cases

- Submit ordinary documented malformed package missing required root manifest; check clear field/form guidance and unchanged catalog, correct package and submit once for review.

### Pass criteria

- Identity/role visible.
- Package-root requirement stated before or during validation.
- Reviewer queue is obvious.

### Fail criteria

- Empty catalog has no submit-review-install path.
- Pending item hidden under confusing Administration/Skill review labels.
- Confirmation checkbox failure silent.

### Blocked criteria

- Actual registry, supported worker/reviewer role or package version unavailable; native preview parity not inferred from stable.

### Evidence

- Role-labeled catalog/submit/error/pending screens, package name/version/digest and reviewer queue item ID.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove only test pending package/registry after preserving review evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
