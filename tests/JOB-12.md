---
type: "Soulsteads Test Case"
title: "JOB-12: Persistent report workspace"
description: "Executable Soulsteads test case JOB-12."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-12"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 64
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-11"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Computer", "Harness"]
x-soulsteads-role: "Workspace operator and owner controlling the report viewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-12: Persistent report workspace

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-11](JOB-11.md)

**User job:** Agent creates report retrievable tomorrow.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Agent Computer, Harness

**Role:** Workspace operator and owner controlling the report viewer

**Severity:** P0

### Preconditions / fixtures

- Actual supported Computer workspace with isolated rootless engine and harmless input/report data; record CLI/service builds and real guest viewer availability separately from local file persistence.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Import inputs to Computer workspace.
2. Agent creates report.
3. Stop/restart workspace.
4. Human opens viewer, takes control, hands back, exports artifact.

### Expected results

1. The expected input bytes are available at the documented workspace path.
2. The agent creates the report in the intended workspace and its content derives from the fixture input.
3. Restart opens the same workspace and the report's content matches its pre-stop bytes.
4. The viewer identifies the active controller at each transfer, and the exported artifact matches the persisted report.

### Negative / recovery cases

- Stop/restart same disposable workspace and verify report digest. If guest browser cannot launch under supported isolation, mark actual viewer/handoff blocked, retain file persistence evidence, never substitute host browser or weaken sandbox.

### Pass criteria

- Files persist; control owner explicit; viewer key private/session-bound.

### Fail criteria

- Report lost with chat/session; control handoff silent.

### Blocked criteria

- Block missing supported engine, writable state or actual guest browser; physical device and private remote access are separate qualification lanes.

### Evidence

- Workspace ID, input/report digests before/after restart, actual viewer session screenshot/control state transitions, exact export receipt, blocked browser reason if applicable.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Explicitly return control, close viewer, stop workspace and remove only fixture state after evidence exported.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
