---
type: "Soulsteads Test Case"
title: "HOME-01: Create worker and reviewer Homes"
description: "Executable Soulsteads test case HOME-01."
tags: ["soulsteads", "test-case", "05-reviewed-skill-adoption", "cli"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HOME-01"
x-soulsteads-source: "journeys/05-reviewed-skill-adoption.md"
x-soulsteads-phase: "05-reviewed-skill-adoption"
x-soulsteads-order: 21
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["terminal", "log", "observed-result"]
x-soulsteads-products: ["Agent Home"]
x-soulsteads-role: "Local operator creating distinct worker and reviewer Homes"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HOME-01: Create worker and reviewer Homes

Source: [journeys/05-reviewed-skill-adoption.md](../journeys/05-reviewed-skill-adoption.md)

**User job:** Define portable agent identities.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Agent Home

**Role:** Local operator creating distinct worker and reviewer Homes

**Severity:** P0

### Preconditions / fixtures

- Actual Home release/source and disposable owned root, separate worker/reviewer identities with local Git-tracked benign files; supported runtime fixture.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create worker Home.
2. Create reviewer Home.
3. Try unsafe ancestor directory.
4. Verify both Homes.
5. Dry-run launch.

### Expected results

1. The worker Home is created at the selected location with the expected readable, editable, Git-tracked files.
2. The reviewer Home resides at its own location and shows the intended reviewer identity and files.
3. The unsafe fixture path is refused with the offending ancestor and a safe path correction.
4. Both verification runs give a readable verdict and actionable next step for the selected Home.
5. The dry run shows the chosen Home and resolved launch inputs without starting the actual agent.

### Negative / recovery cases

- Choose ordinary invalid/disallowed fixture path through documented validation, check explanation and correct owned path; dry-run only does not prove activation.

### Pass criteria

- Files are readable/editable and Git-tracked.
- Unsafe path error names offending ancestor and fix.
- Verify starts with plain verdict and next command.

### Fail criteria

- Passed status with activation_ready false and no explanation.
- Dry-run hides whether runtime installed/authenticated.

### Blocked criteria

- Compatible Home build, supported local Git/runtime or private root prerequisite not available; dry-run clearly separated from real launch.

### Evidence

- Exact build, paths and role names redacted as needed, created file digests, verified status and safe invalid-path feedback, actual dry-run/launch result if authorized.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove only disposable Homes after retaining file manifests and status; no production profile mutation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
