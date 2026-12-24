---
type: "Soulsteads Test Case"
title: "SKILL-02: Approve and install into Home"
description: "Executable Soulsteads test case SKILL-02."
tags: ["soulsteads", "test-case", "05-reviewed-skill-adoption", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SKILL-02"
x-soulsteads-source: "journeys/05-reviewed-skill-adoption.md"
x-soulsteads-phase: "05-reviewed-skill-adoption"
x-soulsteads-order: 23
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["SKILL-01"]
x-soulsteads-evidence: ["api-response", "log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SKILL-02: Approve and install into Home

Source: [journeys/05-reviewed-skill-adoption.md](../journeys/05-reviewed-skill-adoption.md)

Depends on: [SKILL-01](SKILL-01.md)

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
