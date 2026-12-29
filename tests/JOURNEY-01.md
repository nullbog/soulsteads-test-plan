---
type: "Soulsteads Test Case"
title: "JOURNEY-01: First team job end to end"
description: "Executable Soulsteads test case JOURNEY-01."
tags: ["soulsteads", "test-case", "10-recovery-privacy-and-release-truth", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOURNEY-01"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "10-recovery-privacy-and-release-truth"
x-soulsteads-order: 38
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Messaging", "Harness", "Home"]
x-soulsteads-role: "Team owner, assigned worker and independent reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOURNEY-01: First team job end to end

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

**User job:** Team completes release checklist with agents.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Messaging, Harness, Home

**Role:** Team owner, assigned worker and independent reviewer

**Severity:** P0

### Preconditions / fixtures

- Disposable exact-build Home/Router/Harness/Messaging/Workboard/Manager lanes, local deterministic backend and harmless synthetic release checklist issue, distinct worker/reviewer roles; no publishing.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create worker/reviewer Homes.
2. Start Router/Harness/Messaging.
3. Create Workboard TEAM project/sprint/issue.
4. Worker claims issue and asks agent for help.
5. Worker submits evidence.
6. Reviewer requests changes, worker resubmits, reviewer approves.
7. Mark Done.
8. Manager links to tools/final state.

### Expected results

1. The worker and reviewer have distinct Home paths and identities. Each opens its own instructions and workspace.
2. Router reports the chosen model, Harness completes a harmless turn, and Messaging shows its reply in the intended conversation.
3. The TEAM board shows one sprint and one issue with the recorded key, acceptance criteria and initial state.
4. The issue displays the worker as claimant. The agent reply addresses the same issue key and reaches only the worker's conversation.
5. The review view shows each submitted artifact on that issue with the worker's identity and submission time.
6. The first decision and reason stay in history. The new submission has a separate revision, and the reviewer approves that revision.
7. The board persists Done after reload, with no outstanding claim or unresolved review requirement.
8. Manager identifies the enrolled services and the links return the reviewer to the same final issue and evidence. Record missing deep links separately from service availability.

### Negative / recovery cases

- Return the fixture issue once. The review reason remains visible to the worker, and the first submission cannot be mistaken for acceptance.
- Have reviewer request a concrete local revision, preserve first submission/evidence and then verify resubmission and approval. Restart relevant fixture service and reopen same issue; record any manual reconciliation as friction or failure against claimed integration.

### Pass criteria

- One story across products; identity/state/next actor agree.
- Sign-ins/keys/CLI escapes counted and justified.

### Fail criteria

- User must relay context between chat, board, and consoles manually.
- Final state differs across Workboard, Messaging, Manager.

### Blocked criteria

- Block any missing required runtime/model fixture, role separation, actual team board or native handoff; report each standalone success without claiming complete end-to-end.

### Evidence

- Each product/build, worker/reviewer/issue/session IDs, checklist artifact digest and revision history, final state cross-view, native link and count of manual sign-ins/CLI escapes.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Close fixture issue, stop local services and archive redacted evidence, remove only isolated accounts/data.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
