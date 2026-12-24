---
type: "Test Journey"
title: "Admin lifecycle"
description: "Soulsteads test plan concept: Admin lifecycle."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/16-admin-lifecycle.md"
---

# Admin lifecycle

## ADMIN-01: Team deployment guide

**User job:** Deploy for a small team safely

### Steps

1. Follow guide on clean host
2. Configure TLS/reverse proxy or loopback-only
3. Invite second user/agent

### Pass criteria

- Guide states limits
- Second identity completes job

### Fail criteria

- Single-operator product claimed team-ready

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ADMIN-02: Backup/restore drill

**User job:** Restore state after loss

### Steps

1. Backup all state
2. Delete disposable copy
3. Restore and rerun smoke

### Pass criteria

- State/evidence survive
- Restore receipt clear

### Fail criteria

- Silent data loss

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ADMIN-03: Upgrade/rollback drill

**User job:** Upgrade without breaking jobs

### Steps

1. Record versions
2. Upgrade one product
3. Rerun JOB smoke
4. Rollback

### Pass criteria

- Version matrix and compatibility clear

### Fail criteria

- Docs/release/main mismatch breaks journey

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ADMIN-04: Audit export

**User job:** Answer who approved what

### Steps

1. Export audit for approval/job
2. Inspect actor/destination/time/result
3. Share redacted copy

### Pass criteria

- Export complete and redacted

### Fail criteria

- Audit trapped in UI or leaks secrets

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
