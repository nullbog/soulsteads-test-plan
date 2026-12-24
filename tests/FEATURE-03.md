---
type: "Soulsteads Test Case"
title: "FEATURE-03: Challenge regression"
description: "Executable Soulsteads test case FEATURE-03."
tags: ["soulsteads", "test-case", "20-feature-expectations", "static"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "FEATURE-03"
x-soulsteads-source: "journeys/20-feature-expectations.md"
x-soulsteads-phase: "20-feature-expectations"
x-soulsteads-order: 100
x-soulsteads-automation-class: "static"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["FEATURE-02"]
x-soulsteads-evidence: ["url", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# FEATURE-03: Challenge regression

Source: [journeys/20-feature-expectations.md](../journeys/20-feature-expectations.md)

Depends on: [FEATURE-02](FEATURE-02.md)

**User job:** Prevent known friction returning

### Steps

1. Run challenge map tests
2. Compare known failures baseline

### Pass criteria

- Known failures shrink or stay explicit

### Fail criteria

- Friction reintroduced silently

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
