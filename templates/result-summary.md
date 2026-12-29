---
type: "Test Template"
title: "Result summary"
description: "Soulsteads test plan concept: Result summary."
tags: ["soulsteads", "test-plan", "templates"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "templates/result-summary.md"
---

# Result summary

Generate the [run summary](../docs/24-recording-a-run.md) and reconcile it with this decision. Include the exact selected case list whenever the report is a subset.

- Run identifier, baseline and plan revision
- Assigned reviewer and reviewed evidence folder
- Planned cases and variants, with pending and unreported counts by severity
- Blockers with named owners, required fixtures and next steps
- Distinct engine, browser, model, account and device lanes
- Prior defects, retest links and remaining scope

- Run date:
- Tester:
- Release/main commit:
- OS/browser/viewport:
- Model: mock / real
- Journey:
- Tests passed:
- Tests failed:
- Tests blocked:
- P0 defects:
- P1 defects:
- Time to first agent reply:
- Time to first Done issue:
- Sign-ins required:
- Keys copied:
- CLI escapes:
- Evidence folder:
- Release decision: PASS / FAIL / BLOCKED

## Pass criteria

- Every required field is completed with specific evidence, build/baseline, owner, and next step.
- Pass/fail/blocked result is unambiguous.

## Fail criteria

- Required fields are blank, vague, or copied without evidence.
- Result cannot be reproduced from the recorded steps/state.
