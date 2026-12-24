---
type: "Soulsteads Test Case"
title: "MOB-01: Mobile primary flows"
description: "Executable Soulsteads test case MOB-01."
tags: ["soulsteads", "test-case", "10-recovery-privacy-and-release-truth", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MOB-01"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "10-recovery-privacy-and-release-truth"
x-soulsteads-order: 42
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOURNEY-05"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MOB-01: Mobile primary flows

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

Depends on: [JOURNEY-05](JOURNEY-05.md)

**User job:** Complete primary decisions from a phone.

### Steps

1. Sign in and complete primary action in every console at 390x844.

### Pass criteria

- No horizontal page overflow.
- Primary action reachable; dialogs readable.

### Fail criteria

- Board/table/console hides action or requires desktop.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
