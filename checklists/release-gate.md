---
type: "Test Checklist"
title: "Release gate"
description: "Soulsteads test plan concept: Release gate."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/release-gate.md"
---

# Release gate

Must pass: WEB-01, WEB-02, START-01, ID-01, ID-02, MSG-01, BOARD-03, SKILL-02, FORGE-01, GATE-02, MGR-02, MGR-03, JOURNEY-01, JOURNEY-05, A11Y-01, MOB-01, SEC-01.

Release fails if setup generates rejected config, approval target is ambiguous, first team job requires source knowledge, website/live disagree, sign-in recovery is missing, primary action is hidden, reload/restart loses work without warning, timestamps make fresh state look stale, mobile primary flow overflows, or observer/outsider can mutate/see private state.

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
