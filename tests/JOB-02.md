---
type: "Soulsteads Test Case"
title: "JOB-02: Shared board for team agents"
description: "Executable Soulsteads test case JOB-02."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-02"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 54
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Harness"]
x-soulsteads-role: "Project owner, assigned worker and independent reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-02: Shared board for team agents

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-01](JOB-01.md)

**User job:** Coordinate humans/agents on shared work.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard, Harness

**Role:** Project owner, assigned worker and independent reviewer

**Severity:** P0

### Preconditions / fixtures

- Actual Workboard disposable team project, owner, worker, independent reviewer, benign local checklist file; supported identities and integration only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create project/sprint via supported UI, record independent user/agent roles and documented enrollment/keys without exposing secrets
2. Create issue with concrete acceptance criteria/assignee and verify actual board entry
3. Worker opens assigned issue, claims/starts supported task and produces harmless local report; record lease/next actor where supported
4. Submit evidence with exact report digest and reviewer requests correction or approves as supported
5. Reviewer independently checks criteria and evidence; owner completes Done if distinct from approval
6. Reload all supported role views and verify item history, status, evidence and next actor; acknowledge manual integrations

### Expected results

1. The disposable project and sprint exist and the owner, worker and reviewer have distinct documented roles with private credential values.
2. One board entry appears with the assigned worker, exact acceptance criteria and a stable issue ID.
3. The worker uses the same issue to claim the task and produce the expected local report, with the claim and any supported lease or next actor visible.
4. The recorded submission points to the exact report digest, and the reviewer decision or requested correction is tied to that submission.
5. Independent review verifies the criterion against the artifact. Any separate Done transition appears under the intended owner role.
6. Each reopened role view shows the same item, evidence and decision history with the state and next actor appropriate to that role.

### Negative / recovery cases

- Return one fixture submission because its artifact digest differs from the actual file. The Workboard history retains the requested correction and keeps completion unavailable until the reviewer accepts corrected evidence.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Registration/roles and next actor discoverable via supported UI or clear documented handoff
- Worker, independent review and actual accepted evidence identify same issue
- Approval vs Done/lease/metrics truthful and durable

### Fail criteria

- Unclear role key/or undocumented operator step, approved item looks unfinished without reason
- Unreviewed marked Done, lost evidence, wrong worker or reviewer identity
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Project/sprint/issue IDs, role-labeled screenshots, claim/evidence/report digest and independent review.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
