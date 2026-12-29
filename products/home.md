---
type: "Product Test Surface"
title: "Agent Home"
description: "Soulsteads test plan concept: Agent Home."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/home.md"
---

# Agent Home

Portable editable agent identity and skills.



## PRODUCT-HOME-HOME-01: Create worker and reviewer Homes

**Related journey:** [HOME-01](../tests/HOME-01.md) (same user capability, independently scoped product check).

**User job:** Define portable agent identities.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Agent Home

**Role:** Local operator creating distinct worker and reviewer Homes

**Severity:** P0

### Preconditions / fixtures

- Actual Home release/source and disposable owned root, separate worker/reviewer identities with local Git-tracked benign files; supported runtime fixture. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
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

## PRODUCT-HOME-SKILL-02: Approve and install into Home

**Related journey:** [SKILL-02](../tests/SKILL-02.md) (same user capability, independently scoped product check).

**User job:** Adopt reviewed skill safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Skillstore, Agent Home, Workboard

**Role:** Reviewer approving a release and worker adopting it

**Severity:** P0

### Preconditions / fixtures

- Actual Skillstore registry with harmless pending fixture checklist, independent reviewer, documented Home import and supported local agent/Workboard fixture if available. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Reviewer opens release detail.
2. Approve with note.
3. Verify catalog shows reviewed version.
4. Stage skill outside Home.
5. Import into worker Home.
6. Run worker with skill on Workboard issue.

### Expected results

1. The reviewer opens the pending release with package identity, version, digest and provenance in view.
2. Approval is an explicit decision, and the recorded reviewer note and receipt belong to the selected version.
3. The catalog shows the approved version with the same digest and reviewer information.
4. The staged copy remains outside the worker Home and can be inspected against the approved digest.
5. The import reports success with the pinned version and digest in the intended worker Home and exposes the documented rollback route.
6. The worker uses the imported skill on the actual assigned fixture issue and produces the expected task evidence tied to that skill version.

### Negative / recovery cases

- Reject one fixture revision and verify it remains unapproved; approve different exact version with note; use documented supported pin/rollback for harmless second fixture revision, verify original approved digest retained.

### Pass criteria

- Approve/reject are explicit actions.
- Version, digest, reviewer, provenance, receipt visible.
- Home import success is not silent.
- Rollback path clear.

### Fail criteria

- Approve hidden in expandable summary without primary action.
- Install semantics differ between install/adopt without guidance.

### Blocked criteria

- Independent reviewer, approved package, compatible Home/runtime or Workboard fixture unavailable; package adoption and actual worker use distinct lanes.

### Evidence

- Reviewed skill ID/version/digest/receipt, reviewer note, staged/Home file digest, actual harmless worker task result and rollback outcome where supported.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Remove only disposable Home and test skill/board state after retaining receipts and review evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
