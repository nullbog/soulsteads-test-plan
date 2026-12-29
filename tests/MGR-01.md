---
type: "Soulsteads Test Case"
title: "MGR-01: Empty first run"
description: "Executable Soulsteads test case MGR-01."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-01"
x-soulsteads-source: "journeys/08-operate-the-suite.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 31
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Manager"]
x-soulsteads-role: "First-time local Manager owner setting up a team service"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-01: Empty first run

Source: [journeys/08-operate-the-suite.md](../journeys/08-operate-the-suite.md)

**User job:** Add first team tool.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager

**Role:** First-time local Manager owner setting up a team service

**Severity:** P0

### Preconditions / fixtures

- Actual Manager fresh disposable state and supported local install, only local console enrolled; distinguish published v0.2.0 Access key vs newer source enrollment.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Start Manager with only itself registered.
2. Sign in with wrong/correct key.
3. Read Overview.
4. Click Register Workboard.

### Expected results

1. The fresh Overview identifies Manager as running and lists only the registered Manager entry.
2. The wrong key receives a usable refusal with documented key-location guidance. The correct key opens the owner view.
3. Overview offers the visible starting actions for Workboard, Software or adding a machine as applicable to the current build.
4. Register Workboard opens Setup for the existing local machine, with the Workboard kind, name, port and app URL shown for review.

### Negative / recovery cases

- Use documented wrong disposable credential, verify useful help and no state disclosure; correct sign-in; cancel Workboard preview and confirm no inventory change.

### Pass criteria

- First-run card says Manager is running and offers Workboard/Software/
  Add machine.
- Setup defaults existing/local/workboard/team-board/7878/app URL.
- Legacy key help says where key file lives.

### Fail criteria

- Empty inventory/filters only.
- Setup defaults east/atlas/generic policy in configured suite.

### Blocked criteria

- Actual running service, documented owner proof or supported Setup UI unavailable; released vs source gap recorded.

### Evidence

- Exact asset digest/source SHA, blank form and error/redacted sign-in, first run Overview/Machines and first-action preview/cancel.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out and stop only disposable Manager after evidence; no real account changes.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
