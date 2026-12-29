---
type: "Soulsteads Test Case"
title: "JOB-14: Onboard/remove teammate or agent"
description: "Executable Soulsteads test case JOB-14."
tags: ["soulsteads", "test-case", "12-desired-team-jobs", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "JOB-14"
x-soulsteads-source: "journeys/12-desired-team-jobs.md"
x-soulsteads-phase: "12-desired-team-jobs"
x-soulsteads-order: 66
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["JOB-13"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard", "Gateway", "Agent Home"]
x-soulsteads-role: "Team owner managing separate human and agent fixture identities"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-14: Onboard/remove teammate or agent

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-13](JOB-13.md)

**User job:** Grant and revoke access safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager, Workboard, Gateway, Agent Home

**Role:** Team owner managing separate human and agent fixture identities

**Severity:** P0

### Preconditions / fixtures

- Separate disposable owner/team-member/agent identities, supported local role/project assignment and one harmless checklist issue; never real owner keys or teammates.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Invite/register human/agent.
2. Assign role/project/policy and scoped keys.
3. Complete first job checklist.
4. Remove/revoke and audit orphan access.

### Expected results

1. The invited human or registered agent appears with a stable identity in the intended team scope.
2. The recorded assignment identifies the selected project, role and scoped policy or credential without exposing the secret.
3. The new identity completes the fixture checklist and leaves evidence for the actual first job.
4. Revocation returns a receipt for that identity, ordinary access reflects removal, and any leftover grant is explicitly identified.

### Negative / recovery cases

- Check normal role and membership display before and after approved removal; verify removed identity is no longer shown active via documented administrative view. Retain issue/evidence and record orphaned entries as unresolved; do not conduct intrusion testing.

### Pass criteria

- Role/keys/projects/approvals/revocation receipt visible.

### Fail criteria

- Shared owner key, orphan keys, unclear removal.

### Blocked criteria

- Block absent supported multiple-user/agent assignment, distinct test identities, auditable revocation or required operator consent.

### Evidence

- Redacted role/project IDs, invitation/registration and first-use receipt, owner decision, removal receipt and final authorized roster/audit.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Revoke/remove disposable credentials and members through normal documented owner path; retain redacted audit.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
