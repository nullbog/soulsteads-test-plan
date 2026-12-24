---
type: "Test Checklist"
title: "Security review"
description: "Soulsteads test plan concept: Security review."
tags: ["soulsteads", "test-plan", "checklists"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "checklists/security-review.md"
---

# Security review

- [ ] Threat model reviewed
- [ ] Prompt injection tests passed
- [ ] Approval exactness/replay/expiry tested
- [ ] Revocation/offboarding tested
- [ ] Secret redaction searched in evidence
- [ ] Audit export reviewed
- [ ] Dependency/update policy checked
- [ ] Single-operator limits labeled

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
