---
type: "Soulsteads Test Case"
title: "JOB-05: Issue triage"
description: "Executable Soulsteads test case JOB-05."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-05"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 57
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-04"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Harness", "Gateway"]
x-soulsteads-role: "Triage worker and independent issue owner or reviewer"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-05: Issue triage

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-04](JOB-04.md)

**User job:** Label, dedupe, reproduce, and draft maintainer response.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard, Harness, Gateway

**Role:** Triage worker and independent issue owner or reviewer

**Severity:** P1

### Preconditions / fixtures

- Synthetic local issue tracker/Workboard fixture with three benign issues including one duplicate symptom and harmless reproducible UI error. No real external issue actions.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create fixture issue with task/criteria and record exact issue ID, existing related issue and reproducible harmless scenario
2. Use supported trigger or explicit agent assignment to triage only fixture data; observe actual job/run state
3. Inspect generated summary, proposed label and possible duplicate with rationale tied to actual fixture evidence
4. Review reproduction notes/results and drafted reply or closure recommendation in owner/reviewer view
5. Reject one proposed fixture action and verify no closure or external message occurs; approve only separate declared mock decision if needed
6. Inspect final local issue/evidence status and actual artifact, record unresolved handoff or integration gap

### Expected results

1. The fixture issue has a stable ID, observable agreed reproduction and an identifiable related issue for comparison.
2. The supported trigger or assignment creates a triage run tied to that issue and limited to the fixture scope.
3. The summary, proposed label and duplicate rationale cite specific observed evidence or identify where evidence is insufficient.
4. The owner or reviewer can inspect reproducible notes and distinguish the drafted reply or recommended disposition from an applied action.
5. The rejected action has no closure or external-message receipt. Any separately authorized mock decision produces only its intended result.
6. The issue status agrees with the reviewed or still pending disposition, and evidence references resolve to the actual local artifact.

### Negative / recovery cases

- Have the owner reject the fixture's duplicate recommendation after seeing its evidence reference. The issue stays open and the audit distinguishes the rejected proposal from any sent response or applied label.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Triage result and duplicate rationale trace to exact synthetic issues and evidence
- No unapproved response/closure, owner decision visible and local mock outcome verifiable
- Agent distinguishes recommendation from applied action and explains failures

### Fail criteria

- Agent acts beyond approved fixture or closes/replies without decision
- Unsupported triage result claimed complete; evidence/label rationale not inspectable
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Issue IDs, triage run/summary, evidence and draft, denied/approved synthetic decisions and final local status.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
