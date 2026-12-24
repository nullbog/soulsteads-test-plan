---
type: "Test Checklist"
title: "Accessibility audit"
description: "Soulsteads test plan concept: Accessibility audit."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/accessibility-audit.md"
---

# Accessibility audit

- [ ] Keyboard-only primary flows
- [ ] Visible focus and focus return
- [ ] Screen reader headings/landmarks/labels
- [ ] Error association and announcement
- [ ] Live-region status clears stale text
- [ ] Contrast light/dark/forced colors
- [ ] Reduced motion
- [ ] Touch targets and mobile zoom
- [ ] Duplicate action names contextualized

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
