---
type: "Test Checklist"
title: "Smoke test"
description: "Soulsteads test plan concept: Smoke test."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/smoke-test.md"
---

# Smoke test

Run before demos and after major merges.

- [ ] WEB-01 Five-second category test
- [ ] START-01 Canonical install path
- [ ] ID-01 Wrong credential recovery
- [ ] MSG-01 First agent reply
- [ ] BOARD-03 Claim, work, evidence, review, Done
- [ ] SKILL-02 Approve and install into Home
- [ ] FORGE-01 First workflow run
- [ ] GATE-02 Exact approval
- [ ] MGR-02 Setup generates valid policy
- [ ] JOURNEY-01 First team job end to end

**Pass:** All checked tests pass with evidence. **Fail:** Any P0/P1 failure. **Blocked:** Record prerequisite; do not call the smoke test passed.

## Pass criteria

- Every required checklist item is checked with evidence linked.
- Any unchecked item is explicitly marked blocked with owner and next step.
- No P0/P1 failure is hidden by a partial pass.

## Fail criteria

- A required item is unchecked without blocked reason.
- Evidence is missing, stale, or from a different build/baseline.
- A known failure is marked pass without retest evidence.

## Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
