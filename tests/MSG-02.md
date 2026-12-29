---
type: "Soulsteads Test Case"
title: "MSG-02: Stop, approval, and attention"
description: "Executable Soulsteads test case MSG-02."
tags: ["soulsteads", "test-case", "03-talk-to-an-agent", "chat"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MSG-02"
x-soulsteads-source: "journeys/03-talk-to-an-agent.md"
x-soulsteads-phase: "03-talk-to-an-agent"
x-soulsteads-order: 9
x-soulsteads-automation-class: "chat"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MSG-01"]
x-soulsteads-evidence: ["transcript", "screenshot"]
x-soulsteads-products: ["Messaging", "Harness"]
x-soulsteads-role: "Agent user acting as the fixture approval owner"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MSG-02: Stop, approval, and attention

Source: [journeys/03-talk-to-an-agent.md](../journeys/03-talk-to-an-agent.md)

Depends on: [MSG-01](MSG-01.md)

**User job:** Interrupt or approve agent action safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging, Harness

**Role:** Agent user acting as the fixture approval owner

**Severity:** P0

### Preconditions / fixtures

- Actual Messaging with bounded long-running local model fixture and supported cancel UI; optional separate benign approval on local mock fixture with explicit owner consent.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Start long turn.
2. Stop/cancel.
3. Trigger approval-required action if supported.
4. Deny once; repeat and approve once.

### Expected results

1. The long turn enters a visible running or waiting state and exposes the supported Stop control.
2. Stopping changes the turn to cancelled or stopped, labels partial output if present, and returns the composer to a usable state.
3. A supported approval-required action appears as pending with its exact effect. If unavailable, the documented limitation is visible and the lane is recorded as blocked.
4. The denied request has no fixture effect. A separate approved request produces the expected effect once and leaves a clear decision status.

### Negative / recovery cases

- Cancel one turn and verify partial output labeled stopped and next prompt usable; for supported benign test decision cancel/deny with no effect, approve separate authorized request only, no real external effects.

### Pass criteria

- Stop state is explicit; partial output preserved/labeled.
- Approval shows exact action and result.
- Needs attention absence is explained if no approval surface exists.

### Fail criteria

- Cancel looks like completion.
- Approval target ambiguous.
- User cannot tell whether approvals are disabled or elsewhere.

### Blocked criteria

- Long-turn fixture or supported approval surface unavailable; cancel and approval lanes separate, no assumed attention queue.

### Evidence

- Pre/post stop actual transcript, time/status and next reply; approved/denied mock decision context and local receipt only, no secrets.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Finish/cancel all disposable turns; close mock decision fixture and stop test backend.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
