---
type: "Test Journey"
title: "Scheduled readiness"
description: "Soulsteads test plan concept: Scheduled readiness."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/06-scheduled-readiness.md"
---

# Scheduled readiness

Forge schedule → workflow run → evidence → Workboard/Gateway follow-up.



## FORGE-01: First workflow run

**User job:** Run release-readiness workflow.

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Forge

**Role:** Forge operator running the first workflow on a disposable database

**Severity:** P0

### Preconditions / fixtures

- Actual Forge release/source with dedicated empty test PostgreSQL and documented no-model release-readiness echo/checklist fixture. No live GitHub or other provider.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Initialize Forge/PostgreSQL.
2. Sign in.
3. Inspect empty Overview.
4. Import release-readiness with dry-run.
5. Open Workflows and run workflow.
6. Inspect run detail.

### Expected results

1. The disposable Forge instance initializes with the intended PostgreSQL database and produces a live setup outcome.
2. The owner or operator reaches the signed-in Forge workspace.
3. The empty Overview guides the operator toward creating or importing the first workflow.
4. Dry-run validation identifies release-readiness and its proposed workflow definition, with the import or commit step clearly distinguished.
5. After the documented import completes, Workflows exposes the selected definition and starts a run with a stable ID.
6. Run detail shows that ID, its steps, captured output and evidence, and the observed terminal status.

### Negative / recovery cases

- Preview/dry-run bundle, cancel invalid harmless parameter and verify no unexpected run; correct and re-run supported fixture, compare exact final report.

### Pass criteria

- Empty state leads to import/create first workflow.
- Workflow table has explicit Open/Run.
- Run detail shows steps, output, evidence, terminal status.

### Fail criteria

- Create schedule appears before workflow exists as primary path.
- Run hidden behind workflow name only.
- Operations raw JSON is the obvious path.

### Blocked criteria

- Dedicated PostgreSQL, supported runtime or example bundle unavailable. Metadata collector separate from binary verification.

### Evidence

- Exact build/database lane, empty Overview, workflow definition and actual run ID, steps/output and terminal report digest.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop only disposable Forge/database after preserving run and receipts; no real release actions.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## FORGE-02: Schedule lifecycle

**User job:** Automate recurring readiness.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Forge

**Role:** Workflow operator responsible for schedule timing and state

**Severity:** P1

### Preconditions / fixtures

- Actual Forge fixture workflow with harmless output and dedicated PostgreSQL; documented scheduler and America/Chicago plus UTC display, test-only schedule.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Create hourly schedule in America/Chicago.
2. Check timing.
3. Pause, resume, run once, edit, delete.
4. Reload/sign in again.

### Expected results

1. The scheduler saves a fixture entry with the hourly cadence and America/Chicago timezone.
2. The next due timestamp agrees with the hourly schedule in the named timezone.
3. Pause and resume update the scheduler state, run once records a run, edits are reflected in the saved definition, and deletion removes future firing while preserving history.
4. After reload or documented sign-in the schedule's deleted or inactive state and the recorded runs remain intelligible.

### Negative / recovery cases

- Pause and verify no further expected fixture work until resumed; cancel deletion once then perform only approved fixture removal, verify history remains and no duplicate occurrence.

### Pass criteria

- Next due local time and timezone clear.
- Paused/deleted states explicit; history retained.
- Session reload behavior explained.

### Fail criteria

- Header UTC conflicts with local detail without label.
- Delete confirmation/result unclear.

### Blocked criteria

- Supported schedule runner, controlled clock or real observation window unavailable; schedule created does not establish executed run.

### Evidence

- Schedule ID, timestamps/timezone, next due, actual occurrence and linked run outcome, pause/resume/delete receipt and retained history.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Pause/remove only disposable schedule and stop test service after review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## FORGE-03: Operator surfaces

**User job:** Configure providers/runners/plugins/settings safely.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Forge

**Role:** Forge operator reviewing fixture configuration and workflow state

**Severity:** P1

### Preconditions / fixtures

- Actual Forge using dedicated disposable PostgreSQL and no external model; exact release/source, fixture runner/provider or documented no-model examples.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Sign in and navigate Agents, Queues, Approvals, Operations, Skills, Providers, Settings, Transfer and Plugins only where present; record absent/disabled surfaces
2. Inspect empty and populated operator views; identify advanced controls versus ordinary workflow task guidance
3. Find supported provider/runner/plugin configuration via visible navigation; check labels, examples and validation before save
4. Enter harmless invalid fixture input, observe meaningful field guidance; cancel and compare original config
5. If supported and explicitly authorized, save a benign local fixture config and verify receipt/selected status; use test run to verify resulting behavior
6. Return to workflow view and confirm settings mutation is not represented as completed workflow

### Expected results

1. The operator inventory records the exact tabs present and distinguishes unavailable surfaces from pages reached successfully.
2. Empty views offer relevant first setup actions, while populated views identify actual configured objects and distinguish advanced controls from ordinary workflow work.
3. The supported configuration location is reachable through visible navigation and labels each required prerequisite before save.
4. The invalid value is identified by field, and cancel returns to the baseline configuration with the previous values intact.
5. The approved fixture configuration returns a saved confirmation with its selection. A separate local test run corroborates behavior.
6. The workflow page continues to identify the actual run outcome and reports configuration activity separately.

### Negative / recovery cases

- Enter an unsupported fixture provider value and cancel after the field error. Reopening the view shows the saved provider choice, and the workflow history contains no new run.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Advanced surfaces labeled and grouped/searchable as supported
- Field validation/error/allowed prerequisites understandable, cancel preserves config
- Actual configured status and real test workflow result distinguished

### Fail criteria

- Long undifferentiated settings list, duplicate action labels or opaque raw field
- Unsupported plugin install falsely offered; save mutates unselected fixture or exposes credentials
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- View/navigation matrix, blank/invalid form, cancel and approved local receipt, real workflow result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOURNEY-03: Scheduled readiness with approval

**User job:** Run scheduled readiness with approval and evidence.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Forge, Gateway, Workboard

**Role:** Schedule operator, approval owner and issue evidence reviewer

**Severity:** P0

### Preconditions / fixtures

- Actual Forge and dedicated PostgreSQL fixture, Workboard issue, Gateway local benign read-only mock service and human approver, recorded schedule/timezone; no real external request.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Forge schedule triggers readiness workflow.
2. Workflow needs Gateway external read.
3. Operator approves exact request.
4. Forge run completes.
5. Workboard evidence/issue updated.

### Expected results

1. The schedule starts one readiness run with a recorded trigger time and execution ID.
2. The same run shows it is waiting for the scoped Gateway read, with the pending request identifiable.
3. The operator's consent records the exact fixture action and links the resulting decision to the request ID.
4. The Forge run resumes and completes with output or evidence that reflects the approved read.
5. The Workboard issue shows the corresponding run evidence, and its time and result agree with the Forge and Gateway records.

### Negative / recovery cases

- Decline a synthetic pending request on an independent fixture run and verify no local receipt and visible incomplete outcome. Approve a separate exact harmless mock read and observe report and Workboard evidence correlate; retain original denial.

### Pass criteria

- Forge run, Gateway audit, Workboard evidence agree on time/result.

### Fail criteria

- Schedule/run/approval states require manual reconciliation.

### Blocked criteria

- Block missing schedule/database, supported approval or issue link, or operator consent; never equate mock response with real external success.

### Evidence

- Schedule/due time, run/step IDs, synthetic request and approval receipt, report digest, actual issue evidence, timestamps and denied control.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Pause fixture schedule and stop mock service, preserve original run/denial/evidence, clean disposable database only.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
