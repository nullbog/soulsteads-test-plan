---
type: "Test Checklist"
title: "Design partner pilot"
description: "Soulsteads test plan concept: Design partner pilot."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/design-partner-pilot.md"
---

# Design partner pilot

Goal: prove a real team job, not collect compliments.

- [ ] Partner has 2+ people or one builder plus reviewer
- [ ] One job selected: PR review, release board, triage, scoped action, scheduled checker
- [ ] Install path timed from clean machine
- [ ] First value reached without maintainer handholding
- [ ] Approval completed by someone other than installer
- [ ] Evidence inspected by teammate
- [ ] Failure/recovery exercised
- [ ] Partner repeats job in week two
- [ ] Verbatim friction captured with test IDs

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
