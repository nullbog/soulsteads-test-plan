---
type: "Test Checklist"
title: "Manager web UI audit"
description: "Soulsteads test plan concept: Manager web UI audit."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/manager-web-ui-audit.md"
---

# Manager web UI audit

- [ ] Sign-in/enrollment/legacy key/session
- [ ] Navigation grouping and attention badges
- [ ] Overview empty/populated/filtered
- [ ] Agents/Machines/Storage/Containers/Services
- [ ] Applications native handoff
- [ ] Software staged/configured/running/verified
- [ ] MCP Registry enrollment/protocol truth
- [ ] Hermes/OpenClaw discovery/enrollment
- [ ] Activity scope/export/redaction
- [ ] Vault create/confirm/unlock/lock
- [ ] Setup valid policy/preview/validate/apply
- [ ] Health consistency across pages
- [ ] Mobile/keyboard/screen reader/theme/long content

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
