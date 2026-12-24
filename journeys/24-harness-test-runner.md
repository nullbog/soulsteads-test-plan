---
type: "Test Journey"
title: "Harness test runner"
description: "Soulsteads test plan concept: Harness test runner."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/24-harness-test-runner.md"
---

# Harness test runner

## HARNESS-RUN-01: Manifest completeness

**User job:** Turn plan into executable tasks

### Steps

1. Build manifest
2. Compare count/IDs to test index
3. Check automation/human gates

### Pass criteria

- Every named test included
- Criteria preserved

### Fail criteria

- Missing/orphan tests

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-02: Scoped Harness profiles

**User job:** Run agents safely

### Steps

1. Create coordinator/worker/browser/reviewer configs
2. Inspect capabilities
3. Attempt forbidden tool/credential access

### Pass criteria

- Least privilege
- Reviewer read-only

### Fail criteria

- Broad shell/credentials

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-03: Per-test session evidence

**User job:** Prove each result

### Steps

1. Run one static, CLI, API, browser test
2. Inspect session/evidence/result JSON

### Pass criteria

- Session/evidence/criteria linked

### Fail criteria

- Prose-only pass

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-04: Browser UI execution

**User job:** Drive live UIs

### Steps

1. Run Manager/Workboard/Messaging UI tests via browser operator
2. Capture screenshots/DOM/mobile

### Pass criteria

- Live UI evidence
- Accessibility checks

### Fail criteria

- Docs judged as UI

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-05: Human gates and blocked prereqs

**User job:** Stop where required

### Steps

1. Trigger install/external/chat/destructive gate
2. Remove Postgres/Podman/model prereq

### Pass criteria

- Human approval requested
- Blocked explicit

### Fail criteria

- Gate bypassed or blocked marked pass

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-06: Independent review

**User job:** Verify pass claims

### Steps

1. Worker submits results
2. Reviewer checks evidence
3. Challenge unsupported pass

### Pass criteria

- Reviewer separate/read-only
- Insufficient evidence rejected

### Fail criteria

- Self-approval

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## HARNESS-RUN-07: Full report and known failures

**User job:** Decide release readiness

### Steps

1. Aggregate all batches
2. Compare known failures
3. Apply release gate

### Pass criteria

- Counts/severity/regressions clear
- Human items listed

### Fail criteria

- Skipped tests hidden

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
