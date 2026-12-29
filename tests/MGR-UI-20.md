---
type: "Soulsteads Test Case"
title: "MGR-UI-20: Loading stale disconnected"
description: "Executable Soulsteads test case MGR-UI-20."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-20"
x-soulsteads-source: "journeys/23-manager-web-ui.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 144
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Operator of a deliberately slow or disconnected fixture"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-UI-20: Loading stale disconnected

Source: [journeys/23-manager-web-ui.md](../journeys/23-manager-web-ui.md)

**User job:** Know freshness

**Role / build:** Owner of isolated Manager fixture; read-only observer/independent native app role when supported. All live account, private network or consequential fixture mutations need explicit owner authorization. Distinguish released v0.2.0 from exact source.

**Human gate:** false (any real account, network change or consequential fixture mutation still requires explicit approval).

**Products:** Agent Manager

**Role:** Operator of a deliberately slow or disconnected fixture

**Severity:** P0

### Preconditions / fixtures

- Actual running Manager and one disposable reporting resource; controlled test network/service outage only.
- Record exact release asset digest or source SHA, browser/viewport, disposable role and test resource IDs before starting.

### Steps

1. Open known working state, note last successful observation and fixture baseline.
2. Refresh during deliberately slow fixture response and observe loading state without claiming empty/healthy.
3. Stop or disconnect only fixture remote resource, wait normal observation interval, record unavailable/stale message and timestamp.
4. Restore connection and refresh; confirm fresh observation of same record; no duplicate status or blank view.
5. Repeat a failed Manager-side read using approved local fixture or ordinary network disconnect; recover and inspect prior draft/session policy.


### Expected results

1. The baseline identifies the last successful observation and the known fixture state.
2. A slow refresh shows loading without presenting an empty or healthy result as current.
3. Disconnection shows a stale or unavailable message with relevant freshness information.
4. Reconnection refreshes the same record without duplicates or a blank view.
5. A failed Manager-side read exposes recovery and retains the documented draft/session behavior.

### Negative / recovery cases

- Disconnect the fixture after a known observation; show stale/unavailable state and timestamp rather than a new healthy result.
- Use the invalid, empty, disconnected or canceled fixture case above; record its ordinary UI feedback and then restore the fixture. No real service/credential mutation or permission expansion.
- Where the selected build lacks the desired action, retain supported baseline evidence and report a target feature gap rather than inventing a pass.

### Pass criteria

- Loading, filtered-empty, stale and unavailable clearly distinct.
- Old data carrying age never treated as fresh; retry/repair path visible.
- Recovery preserves records and communicates session/draft behavior.

### Fail criteria

- Unexplained white screen, stale looks current, loading presented as zero, recovery duplicates records or silently loses draft.
- Required observed step cannot be completed or evidence does not match exact build/role/fixture.

### Blocked criteria

- Missing actual supported UI/runtime, fixture role, device, consent or required prerequisite. State the exact missing lane.

### Evidence

- Timed baseline/loading/stale/offline/recovered capture, observed fixture condition.
- Record timestamps and observed/expected result; redact credentials and personal data.

### Cleanup

- Restore only disposable fixture state after capturing evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
