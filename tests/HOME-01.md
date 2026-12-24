---
type: "Soulsteads Test Case"
title: "HOME-01: Create worker and reviewer Homes"
description: "Executable Soulsteads test case HOME-01."
tags: ["soulsteads", "test-case", "05-reviewed-skill-adoption", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HOME-01"
x-soulsteads-source: "journeys/05-reviewed-skill-adoption.md"
x-soulsteads-phase: "05-reviewed-skill-adoption"
x-soulsteads-order: 21
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HOME-01: Create worker and reviewer Homes

Source: [journeys/05-reviewed-skill-adoption.md](../journeys/05-reviewed-skill-adoption.md)

**User job:** Define portable agent identities.

### Steps

1. Create worker Home.
2. Create reviewer Home.
3. Try unsafe ancestor directory.
4. Verify both Homes.
5. Dry-run launch.

### Pass criteria

- Files are readable/editable and Git-tracked.
- Unsafe path error names offending ancestor and fix.
- Verify starts with plain verdict and next command.

### Fail criteria

- Passed status with activation_ready false and no explanation.
- Dry-run hides whether runtime installed/authenticated.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
