---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-14: Forge dashboard: run and inspect repeatable work"
description: "Executable Soulsteads test case UI-ACCEPT-14."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-14"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 228
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Forge"]
x-soulsteads-role: "Fixture operator and read-only observer where supported."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-14: Forge dashboard: run and inspect repeatable work

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Run a workflow once, schedule it, and inspect the completed result and recovery state.

**Products:** Forge

**Role:** Fixture operator and read-only observer where supported.

**Human gate:** false (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P1

### Preconditions / fixtures

- Real Forge service with dedicated empty test PostgreSQL, supported release/source; harmless bundled two-step echo/checklist example, no GitHub/live provider actions.

### Steps

1. Open actual dashboard, find first workflow guidance, import documented disposable example via UI or explicit CLI path; verify definition identity.
2. Open workflow and Run action; choose parameters, submit once, observe pending/running/completed steps and final expected report; compare CLI/report only as corroboration.
3. Open Runs detail, inspect each step output, end state, timestamp/timezone and report; reload and verify same result.
4. Create a test schedule using documented near-term occurrence or fixture clock, observe exactly one occurrence linked to its actual run, pause it; do not confuse schedule creation with completed run.
5. Run a separate harmless fixture that returns a known failure, observe failure reason and supported retry/recovery without claiming undo. Restart actual service/database and verify prior run report remains.
6. Use keyboard/mobile to find Runs and review the report; distinguish read-only observer view from operator.


### Expected results

1. The actual dashboard or documented CLI imports the disposable definition with a verifiable identity.
2. One submitted run shows its actual step progression and expected final report; CLI evidence is corroborative.
3. Runs detail and reload show the same outputs, end state, timestamp/timezone and report.
4. The test schedule has exactly one observed occurrence linked to a real run and can be paused.
5. The known failure has an understandable reason and supported recovery; restart retains the earlier report without claiming undo.
6. Keyboard and mobile users can reach Runs and inspect the report with observer and operator roles distinguished.

### Negative / recovery cases

- Duplicate request key/ordinary repeated submission semantics validated according to docs; no real external effects.
- Optional release-readiness report collector is metadata only; no publish/approval or binary integrity claim.

### Pass criteria

- Definition, run, step output, schedule occurrence and final report independently visible and persist after restart.
- Failure and pause/retry clear; actual result not inferred from scheduler or imported bundle.
- Dedicated database and no-model sample documented; operator UI remains usable.

### Fail criteria

- Hidden Run action, status green without actual report, wrong schedule/timezone, lost result, duplicate job without indication, or source-only screenshot treated as release proof.

### Blocked criteria

- No dedicated empty PostgreSQL or supported Forge runtime; fixture schedule environment unavailable.

### Evidence

- Workflow/run/occurrence IDs, actual Runs screenshot, expected report text/digest, failed step and recovery, restart evidence, device/viewport.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Pause only fixture schedule and stop disposable Forge/database; keep report evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
