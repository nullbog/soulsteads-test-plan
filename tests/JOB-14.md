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
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["JOB-13"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# JOB-14: Onboard/remove teammate or agent

Source: [journeys/12-desired-team-jobs.md](../journeys/12-desired-team-jobs.md)

Depends on: [JOB-13](JOB-13.md)

**User job:** Grant and revoke access safely.

### Steps

1. Invite/register human/agent.
2. Assign role/project/policy and scoped keys.
3. Complete first job checklist.
4. Remove/revoke and audit orphan access.

### Pass criteria

- Role/keys/projects/approvals/revocation receipt visible.

### Fail criteria

- Shared owner key, orphan keys, unclear removal.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
