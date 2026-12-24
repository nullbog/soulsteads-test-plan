---
type: "Test Journey"
title: "UI experience"
description: "Soulsteads test plan concept: UI experience."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/19-ui-experience.md"
---

# UI experience

## UX-01: Attention queue

**User job:** See every decision/blocker in one place

### Steps

1. Create approval, blocker, review request, failed run, expiring claim
2. Open attention queue mobile/desktop

### Pass criteria

- Owner/expiry/action/evidence per item

### Fail criteria

- Decisions scattered by console

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UX-02: Identity and boundary banner

**User job:** Know who/what/where agent acts

### Steps

1. Open each console/chat
2. Identify human/agent/role/project/backend/workspace/permissions

### Pass criteria

- Boundary visible without settings hunt

### Fail criteria

- Identity guessed

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UX-03: Next-action empty states

**User job:** Start from empty without docs

### Steps

1. Open fresh products
2. Follow primary CTA only

### Pass criteria

- First job reachable

### Fail criteria

- Empty screen/filter only

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UX-04: Error copy with owner and fix

**User job:** Recover from failure

### Steps

1. Trigger wrong key, invalid policy, upstream 502, unsafe path, missing prereq

### Pass criteria

- Cause/fix/retry safety named

### Fail criteria

- Generic error

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## UX-05: Consistent console shell

**User job:** Transfer learning across products

### Steps

1. Compare auth/status/table/dialog/empty patterns
2. Complete same action in two consoles

### Pass criteria

- Patterns consistent

### Fail criteria

- Vocabulary/session behavior surprises

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
