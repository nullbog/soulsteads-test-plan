---
type: "Product Test Surface"
title: "Agent Skillstore"
description: "Soulsteads test plan concept: Agent Skillstore."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/skillstore.md"
---

# Agent Skillstore

Reviewed versioned skills, provenance, install receipts.



## PRODUCT-SKILLSTORE-SKILL-01: Submit reviewed skill

**Related journey:** [SKILL-01](../tests/SKILL-01.md) (same user capability, independently scoped product check).

**User job:** Share release-checklist skill with team.

### Steps

1. Initialize empty Skillstore.
2. Sign in as worker.
3. Submit package missing root SKILL.md.
4. Submit valid release-checklist 1.0.0.
5. Sign in as reviewer and find pending item.

### Pass criteria

- Identity/role visible.
- Package-root requirement stated before or during validation.
- Reviewer queue is obvious.

### Fail criteria

- Empty catalog has no submit-review-install path.
- Pending item hidden under confusing Administration/Skill review labels.
- Confirmation checkbox failure silent.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-SKILLSTORE-SKILL-02: Approve and install into Home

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
