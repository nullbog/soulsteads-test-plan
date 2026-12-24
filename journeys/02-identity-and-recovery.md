---
type: "Test Journey"
title: "Identity and recovery"
description: "Soulsteads test plan concept: Identity and recovery."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/02-identity-and-recovery.md"
---

# Identity and recovery

Users know who they are, which credential they hold, what it can do, how long session lasts, and how to recover.



## ID-01: Wrong credential recovery

**User job:** Recover from pasting the wrong key/token/password.

### Steps

1. Submit empty credential.
2. Submit wrong credential.
3. Read error and help.
4. Submit correct credential.

### Pass criteria

- Error says credential not accepted and where correct one comes from.
- Help distinguishes owner, worker, reviewer, viewer, operator credentials.
- Correct credential signs in without restart.

### Fail criteria

- Generic error with no source/recovery.
- User cannot tell which key to use.
- Wrong credential locks account without explanation.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ID-02: Session lifetime

**User job:** Know whether reload/restart keeps them signed in.

### Steps

1. Sign in.
2. Reload.
3. Open new tab/deep link.
4. Restart service.
5. Sign out and press Back.

### Pass criteria

- Session behavior matches UI/docs.
- Sign-out prevents edit access via Back/deep link.
- Identity/role visible after sign-in.

### Fail criteria

- Reload signs out without prior explanation.
- Back restores edit access after sign-out.
- Signed-in role invisible.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ID-03: Observer and outsider boundary

**User job:** Share visibility without sharing control.

### Steps

1. Sign in as observer/viewer.
2. Try create, edit, approve, issue key, change policy.
3. Sign in as outsider/revoked key.
4. Open private deep links.

### Pass criteria

- Observer can read allowed state; write actions absent/disabled with reason.
- Outsider learns no private project/key/approval existence.

### Fail criteria

- Viewer can mutate or approve.
- Private names/state leak in errors.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
