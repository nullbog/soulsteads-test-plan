---
type: "Soulsteads Test Case"
title: "JOURNEY-04: Broken suite recovery"
description: "Executable Soulsteads test case JOURNEY-04."
tags: ["soulsteads", "test-case", "10-recovery-privacy-and-release-truth", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOURNEY-04"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "10-recovery-privacy-and-release-truth"
x-soulsteads-order: 40
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOURNEY-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOURNEY-04: Broken suite recovery

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

Depends on: [JOURNEY-02](JOURNEY-02.md)

**User job:** Recover when suite pieces break.

### Steps

1. Stop Workboard, break Manager path, expire Gateway approval,
   revoke worker key, restart Forge/Router/Messaging.
2. Reload every UI during work.
3. Recover each failure.

### Pass criteria

- Each UI says what survived, what failed, next recovery step.
- No silent work loss or duplicate submission.

### Fail criteria

- Generic 401/502/invalid policy with no owner/fix.
- Duplicate evidence/approval/run after retry.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
