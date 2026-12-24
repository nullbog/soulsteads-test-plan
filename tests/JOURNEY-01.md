---
type: "Soulsteads Test Case"
title: "JOURNEY-01: First team job end to end"
description: "Executable Soulsteads test case JOURNEY-01."
tags: ["soulsteads", "test-case", "10-recovery-privacy-and-release-truth", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOURNEY-01"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "10-recovery-privacy-and-release-truth"
x-soulsteads-order: 38
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOURNEY-01: First team job end to end

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

**User job:** Team completes release checklist with agents.

### Steps

1. Create worker/reviewer Homes.
2. Start Router/Harness/Messaging.
3. Create Workboard TEAM project/sprint/issue.
4. Worker claims issue and asks agent for help.
5. Worker submits evidence.
6. Reviewer requests changes, worker resubmits, reviewer approves.
7. Mark Done.
8. Manager links to tools/final state.

### Pass criteria

- One story across products; identity/state/next actor agree.
- Sign-ins/keys/CLI escapes counted and justified.

### Fail criteria

- User must relay context between chat, board, and consoles manually.
- Final state differs across Workboard, Messaging, Manager.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
