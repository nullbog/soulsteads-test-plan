---
type: "Test Journey"
title: "Scale and concurrency"
description: "Soulsteads test plan concept: Scale and concurrency."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/15-scale-and-concurrency.md"
---

# Scale and concurrency

## SCALE-01: Many issues/runs/approvals

**User job:** Scan real team volume

### Steps

1. Create 100+ issues/runs/approvals/resources
2. Search/filter/jump/paginate
3. Test mobile

### Pass criteria

- Primary action findable
- Counts/filters accurate

### Fail criteria

- Overflow or indistinguishable rows

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SCALE-02: Long-running job

**User job:** Monitor work over hours

### Steps

1. Start long workflow/agent session
2. Disconnect/reload/mobile check
3. Cancel or complete

### Pass criteria

- Progress/heartbeat/next actor visible

### Fail criteria

- No status or unsafe cancel

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SCALE-03: Concurrent editors/agents

**User job:** Avoid lost updates

### Steps

1. Edit same issue/policy/skill concurrently
2. Submit conflicting changes

### Pass criteria

- Conflict detected with recovery

### Fail criteria

- Silent overwrite

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
