---
type: "Test Checklist"
title: "Manager onboarding audit"
description: "Soulsteads test plan concept: Manager onboarding audit."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/manager-onboarding-audit.md"
---

# Manager onboarding audit

- [ ] Page states purpose, limits, maturity, platform, service need
- [ ] Install paths distinguish service vs CLI-only vs Homebrew/package/source
- [ ] Preflight checks user/session/arch/glibc/port/existing state
- [ ] Installer prints URL, enrollment command, state, service commands
- [ ] Owner enrollment and legacy key paths separated
- [ ] Empty console primary action adds first team tool
- [ ] Setup generates valid policy and validates before restart
- [ ] Native app handoff warns separate sign-in
- [ ] Health states consistent and fixable
- [ ] Remote access, backup, upgrade, uninstall safe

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
