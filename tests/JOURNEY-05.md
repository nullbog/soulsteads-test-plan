---
type: "Soulsteads Test Case"
title: "JOURNEY-05: Release truth"
description: "Executable Soulsteads test case JOURNEY-05."
tags: ["soulsteads", "test-case", "10-recovery-privacy-and-release-truth", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOURNEY-05"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "10-recovery-privacy-and-release-truth"
x-soulsteads-order: 41
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOURNEY-04"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOURNEY-05: Release truth

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

Depends on: [JOURNEY-04](JOURNEY-04.md)

**User job:** Trust release/website/catalog/main claims.

### Steps

1. Run JOURNEY-01 on published releases.
2. Run JOURNEY-01 on main.
3. Compare website/README/help/UI labels.

### Pass criteria

- Differences labeled release/main/catalog with version/date.
- Website does not undersell or overclaim team features.

### Fail criteria

- User installs release expecting main feature.
- Help says read-only while UI edits, or vice versa.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
