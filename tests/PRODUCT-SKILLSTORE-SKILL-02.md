---
type: "Soulsteads Test Case"
title: "PRODUCT-SKILLSTORE-SKILL-02: Approve and install into Home"
description: "Executable Soulsteads test case PRODUCT-SKILLSTORE-SKILL-02."
tags: ["soulsteads", "test-case", "skillstore", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-SKILLSTORE-SKILL-02"
x-soulsteads-source: "products/skillstore.md"
x-soulsteads-phase: "skillstore"
x-soulsteads-order: 206
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-SKILLSTORE-SKILL-01"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Skillstore", "Agent Home", "Workboard"]
x-soulsteads-role: "Reviewer approving a release and worker adopting it"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-SKILLSTORE-SKILL-02: Approve and install into Home

Source: [products/skillstore.md](../products/skillstore.md)

Depends on: [PRODUCT-SKILLSTORE-SKILL-01](PRODUCT-SKILLSTORE-SKILL-01.md)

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
