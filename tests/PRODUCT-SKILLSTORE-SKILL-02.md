---
type: "Soulsteads Test Case"
title: "PRODUCT-SKILLSTORE-SKILL-02: Approve and install into Home"
description: "Executable Soulsteads test case PRODUCT-SKILLSTORE-SKILL-02."
tags: ["soulsteads", "test-case", "skillstore", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-SKILLSTORE-SKILL-02"
x-soulsteads-source: "products/skillstore.md"
x-soulsteads-phase: "skillstore"
x-soulsteads-order: 206
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-SKILLSTORE-SKILL-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-SKILLSTORE-SKILL-02: Approve and install into Home

Source: [products/skillstore.md](../products/skillstore.md)

Depends on: [PRODUCT-SKILLSTORE-SKILL-01](PRODUCT-SKILLSTORE-SKILL-01.md)

**Related journey:** [SKILL-02](../tests/SKILL-02.md) (same user capability, independently scoped product check).

**User job:** Adopt reviewed skill safely.

### Steps

1. Reviewer opens release detail.
2. Approve with note.
3. Verify catalog shows reviewed version.
4. Stage skill outside Home.
5. Import into worker Home.
6. Run worker with skill on Workboard issue.

### Pass criteria

- Approve/reject are explicit actions.
- Version, digest, reviewer, provenance, receipt visible.
- Home import success is not silent.
- Rollback path clear.

### Fail criteria

- Approve hidden in expandable summary without primary action.
- Install semantics differ between install/adopt without guidance.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
