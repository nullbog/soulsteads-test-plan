---
type: "Soulsteads Test Case"
title: "JOB-01: Talk to coding agent from chat"
description: "Executable Soulsteads test case JOB-01."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-01"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 53
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Messaging", "Harness"]
x-soulsteads-role: "Private workspace user with an existing coding agent"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-01: Talk to coding agent from chat

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

**User job:** Start with one agent and get a useful reply.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Messaging, Harness

**Role:** Private workspace user with an existing coding agent

**Severity:** P0

### Preconditions / fixtures

- Disposable released and source Messaging lanes, exact build/document revision, private test Workspace and deterministic local backend reading one harmless fixture file with a unique marker. No external provider identity.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Install Messaging wedge.
2. Connect existing agent/backend.
3. Sign in and send a file-aware prompt.
4. Reload, stop a long turn, handle approval if triggered.

### Expected results

1. The selected released or source installation reports its actual version and opens the documented local starting surface.
2. The existing agent backend is selectable with an identifiable model, workspace and configured tool scope.
3. The signed-in conversation receives a reply derived from the fixture file's unique marker, with the intended agent identity visible.
4. Reload retains the conversation, Stop clears a long turn's waiting state, and any mock approval displays the exact effect and resulting decision.

### Negative / recovery cases

- Try a documented unavailable fixture backend or ordinary cancellation of a long harmless turn; check waiting clears with meaningful status, then restore backend and verify earlier transcript and marker-based reply remain. Only exercise supported mock approvals with declared outcome.

### Pass criteria

- First reply with agent/backend/model/workspace/tool boundary visible.
- Transcript persists; waiting status clears.

### Fail criteria

- Agent identity is only `local`; approval absence unexplained.

### Blocked criteria

- Mark missing actual connector/backend, installation prerequisites, credentials, or unsupported native UI lane blocked separately; a fixture does not establish real provider delivery.

### Evidence

- Installer receipt and actual version, blank sign-in screen, backend/model/workspace identity, redacted message/session IDs, first reply marker, stop/recovery and reload captures.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop disposable Workspace/backend, preserve evidence, remove only fixture files and accounts.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
