---
type: "Soulsteads Test Case"
title: "FEATURE-02: Demo-to-real parity"
description: "Executable Soulsteads test case FEATURE-02."
tags: ["soulsteads", "test-case", "20-feature-expectations", "static"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "FEATURE-02"
x-soulsteads-source: "journeys/20-feature-expectations.md"
x-soulsteads-phase: "20-feature-expectations"
x-soulsteads-order: 99
x-soulsteads-automation-class: "static"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["FEATURE-01"]
x-soulsteads-evidence: ["url", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# FEATURE-02: Demo-to-real parity

Source: [journeys/20-feature-expectations.md](../journeys/20-feature-expectations.md)

Depends on: [FEATURE-01](FEATURE-01.md)

**User job:** Reproduce demo job

### Steps

1. Watch demo
2. Run same job on fresh install
3. Compare steps/time

### Pass criteria

- Demo reproducible with labeled setup

### Fail criteria

- Demo hides manual relay

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
