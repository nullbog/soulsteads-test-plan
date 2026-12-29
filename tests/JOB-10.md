---
type: "Soulsteads Test Case"
title: "JOB-10: Incident evidence and remediation approval"
description: "Executable Soulsteads test case JOB-10."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-10"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 62
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-09"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Harness", "Gateway"]
x-soulsteads-role: "Incident evidence collector and owner authorizing remediation"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-10: Incident evidence and remediation approval

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-09](JOB-09.md)

**User job:** Collect incident evidence and approve safe remediation.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Workboard, Harness, Gateway

**Role:** Incident evidence collector and owner authorizing remediation

**Severity:** P0

### Preconditions / fixtures

- Fabricated incident in disposable local service, mock alert, known local status/log fixture, independent operator and harmless local remediation approved individually. No production infrastructure.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Alert creates incident task.
2. Agent collects scoped status/logs/artifacts.
3. Human approves remediation.
4. Export timeline/audit.

### Expected results

1. The fixture alert generates an incident task linked to the exact alert and occurrence time.
2. The incident evidence contains scoped status, logs and artifacts whose references resolve to the recorded fixture resources.
3. The approval shows the exact remediation effect, actor and decision, and the fixture records only the approved result.
4. The export preserves the incident timeline, affected artifacts and decision order with stable references.

### Negative / recovery cases

- Reject proposed mock remediation and verify synthetic state unchanged; approve separate benign fixture action after inspecting consequence, confirm exact local receipt. Preserve failure and outcome in timeline.

### Pass criteria

- Timeline, approved actions, artifacts, final decision exportable.

### Fail criteria

- Prod action without exact approval or audit export.

### Blocked criteria

- Block missing actual supported incident workflow, local logs/event export, approval interface or separate operator; no real incident or production remediations proven.

### Evidence

- Synthetic alert/task IDs, selected redacted log/status excerpts, action scope, operator decision, fixture receipt and chronological audit export.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop mock alert/service, retain timeline and destroy only disposable fixture after review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
