---
type: "Soulsteads Test Case"
title: "SKILL-01: Submit reviewed skill"
description: "Executable Soulsteads test case SKILL-01."
tags: ["soulsteads", "test-case", "skillstore", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SKILL-01"
x-soulsteads-source: "products/skillstore.md"
x-soulsteads-phase: "skillstore"
x-soulsteads-order: 179
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SKILL-01: Submit reviewed skill

Source: [products/skillstore.md](../products/skillstore.md)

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
