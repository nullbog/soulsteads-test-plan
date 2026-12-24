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
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOURNEY-02: Reviewed skill used in work

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

Depends on: [JOURNEY-01](JOURNEY-01.md)

**User job:** Use a reviewed skill in real team work.

### Steps

1. Submit/approve skill.
2. Install into worker Home.
3. Worker completes issue using skill.
4. Evidence cites skill version/digest.
5. Reviewer verifies provenance and approves.

### Pass criteria

- Skill version/reviewer/digest visible in evidence chain.

### Fail criteria

- Skill affects work with no provenance or rollback.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
