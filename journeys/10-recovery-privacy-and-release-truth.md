---
type: "Test Journey"
title: "Recovery, privacy, and release truth"
description: "Soulsteads test plan concept: Recovery, privacy, and release truth."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/10-recovery-privacy-and-release-truth.md"
---

# Recovery, privacy, and release truth

Cross-product journeys, accessibility, mobile, security UX, and release truth.



## JOURNEY-01: First team job end to end

**User job:** Team completes release checklist with agents.

### Steps

1. Create worker/reviewer Homes.
2. Start Router/Harness/Messaging.
3. Create Workboard TEAM project/sprint/issue.
4. Worker claims issue and asks agent for help.
5. Worker submits evidence.
6. Reviewer requests changes, worker resubmits, reviewer approves.
7. Mark Done.
8. Manager links to tools/final state.

### Pass criteria

- One story across products; identity/state/next actor agree.
- Sign-ins/keys/CLI escapes counted and justified.

### Fail criteria

- User must relay context between chat, board, and consoles manually.
- Final state differs across Workboard, Messaging, Manager.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOURNEY-02: Reviewed skill used in work

**User job:** Use a reviewed skill in real team work.

### Steps

1. Submit/approve skill.
2. Install into worker Home.
3. Worker completes issue using skill.
4. Evidence cites skill version/digest.
5. Reviewer verifies provenance and approves.

### Pass criteria

- Skill version/reviewer/digest visible in evidence chain.

### Fail criteria

- Skill affects work with no provenance or rollback.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOURNEY-04: Broken suite recovery

**User job:** Recover when suite pieces break.

### Steps

1. Stop Workboard, break Manager path, expire Gateway approval,
   revoke worker key, restart Forge/Router/Messaging.
2. Reload every UI during work.
3. Recover each failure.

### Pass criteria

- Each UI says what survived, what failed, next recovery step.
- No silent work loss or duplicate submission.

### Fail criteria

- Generic 401/502/invalid policy with no owner/fix.
- Duplicate evidence/approval/run after retry.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOURNEY-05: Release truth

**User job:** Trust release/website/catalog/main claims.

### Steps

1. Run JOURNEY-01 on published releases.
2. Run JOURNEY-01 on main.
3. Compare website/README/help/UI labels.

### Pass criteria

- Differences labeled release/main/catalog with version/date.
- Website does not undersell or overclaim team features.

### Fail criteria

- User installs release expecting main feature.
- Help says read-only while UI edits, or vice versa.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## MOB-01: Mobile primary flows

**User job:** Complete primary decisions from a phone.

### Steps

1. Sign in and complete primary action in every console at 390x844.

### Pass criteria

- No horizontal page overflow.
- Primary action reachable; dialogs readable.

### Fail criteria

- Board/table/console hides action or requires desktop.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## SEC-01: Secret handling

**User job:** Handle secrets without leaking them.

### Steps

1. Issue keys, create vault, approve Gateway request, open Computer viewer.
2. Inspect URLs, screenshots, logs, audit, error messages.

### Pass criteria

- Secrets shown once/masked, never in URL/log/screenshot evidence.
- Owner/bootstrap/vault warnings stronger than worker key warnings.

### Fail criteria

- Secret in URL, audit, error, or shared evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
