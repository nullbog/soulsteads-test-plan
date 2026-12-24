---
type: "Test Journey"
title: "Desired team jobs"
description: "Soulsteads test plan concept: Desired team jobs."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/12-desired-team-jobs.md"
---

# Desired team jobs

Acceptance tests for how Soulsteads should work when a team uses it for real jobs. Each test should fail if the user must relay context manually, share broad credentials, guess identity/next actor, or accept evidence that cannot be inspected.

## JOB-01: Talk to coding agent from chat

**User job:** Start with one agent and get a useful reply.

### Steps

1. Install Messaging wedge.
2. Connect existing agent/backend.
3. Sign in and send a file-aware prompt.
4. Reload, stop a long turn, handle approval if triggered.

### Pass criteria

- First reply with agent/backend/model/workspace/tool boundary visible.
- Transcript persists; waiting status clears.

### Fail criteria

- Agent identity is only `local`; approval absence unexplained.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-02: Shared board for team agents

**User job:** Coordinate humans/agents on shared work.

### Steps

1. Create project/sprint.
2. Register worker/reviewer and issue keys.
3. Create issue with criteria; claim, submit evidence, review, Done.

### Pass criteria

- Owner/worker/reviewer/next actor/lease/evidence/metrics clear.
- Registration/key issuance is guided.

### Fail criteria

- CLI/local-operator discovery required; approved work looks unfinished.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-03: Autonomous PR reviewer

**User job:** Review PRs with scoped permissions and evidence.

### Steps

1. Trigger review from PR event/manual run.
2. Claim Workboard task; inspect isolated checkout.
3. Run reviewed PR skill through Harness/model.
4. Post/comment through Gateway-scoped GitHub operations.
5. Escalate sensitive verdict to human.

### Pass criteria

- Findings cite severity/file/line/evidence/confidence.
- Commit, tests, skill/model version, receipts linked.
- Merge/push/admin actions blocked.

### Fail criteria

- Reviewer inherits broad assistant credentials/memory.
- Verdict has no structured evidence or audit trail.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-04: Release readiness board

**User job:** Prepare release with checklist, workflow, approvals, blockers.

### Steps

1. Create release issue/board.
2. Assign reviewed checklist skill.
3. Run/schedule Forge readiness.
4. Approve sensitive Gateway checks.
5. Record go/no-go decision.

### Pass criteria

- Checklist, run, blockers, approvals, decision agree across products.

### Fail criteria

- Team manually reconciles Forge/Workboard/Gateway state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-05: Issue triage

**User job:** Label, dedupe, reproduce, and draft maintainer response.

### Steps

1. New issue triggers triage.
2. Agent summarizes, labels, links duplicates, attaches repro evidence.
3. Maintainer approves reply/closure.

### Pass criteria

- Rationale/evidence visible; maintainer decision recorded.

### Fail criteria

- Agent closes/replies without approval or rationale.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-06: Scoped external action

**User job:** Let agent act externally within bounds.

### Steps

1. Define Gateway route/policy.
2. Issue scoped worker key.
3. Auto-run routine action; approve sensitive exact request; revoke key.

### Pass criteria

- Approval rows distinguishable; audit shows decision/consumption/failure category.
- Provider secret never reaches agent.

### Fail criteria

- Identical approvals, silent cancel, empty 502, broad credential sharing.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-07: Shared skill governance

**User job:** Review, version, install, and rollback team skills.

### Steps

1. Submit skill.
2. Reviewer inspects diff/provenance and approves.
3. Install pinned version into Home.
4. Use in job; rollback bad version.

### Pass criteria

- Version/digest/reviewer/receipt/rollback visible.

### Fail criteria

- Skill affects work without provenance or guided install.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-08: Scheduled recurring work

**User job:** Run readiness/checker workflows on schedule.

### Steps

1. Choose/create workflow.
2. Set schedule/timezone and check timing.
3. Observe run evidence and failure escalation.
4. Pause/resume/delete.

### Pass criteria

- Next due local time, run output, failure owner clear.

### Fail criteria

- First workflow hidden; schedule state/time confusing.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-09: Support draft with human send

**User job:** Draft customer replies safely.

### Steps

1. Ticket enters queue.
2. Agent drafts with reviewed skill/sources.
3. Human edits/approves/sends.
4. Outcome recorded.

### Pass criteria

- Draft sources/confidence/edit history/sent receipt visible.

### Fail criteria

- Agent sends customer message without approval.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-10: Incident evidence and remediation approval

**User job:** Collect incident evidence and approve safe remediation.

### Steps

1. Alert creates incident task.
2. Agent collects scoped status/logs/artifacts.
3. Human approves remediation.
4. Export timeline/audit.

### Pass criteria

- Timeline, approved actions, artifacts, final decision exportable.

### Fail criteria

- Prod action without exact approval or audit export.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-11: Docs/dependency drift checker

**User job:** Detect drift and propose reviewed fix.

### Steps

1. Scheduled checker compares docs/code/deps.
2. Creates issue with evidence.
3. Agent proposes patch; reviewer approves.
4. PR/comment through scoped Gateway.

### Pass criteria

- Drift evidence, tests, reviewer decision linked.

### Fail criteria

- Checker creates noise without evidence or owner.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-12: Persistent report workspace

**User job:** Agent creates report retrievable tomorrow.

### Steps

1. Import inputs to Computer workspace.
2. Agent creates report.
3. Stop/restart workspace.
4. Human opens viewer, takes control, hands back, exports artifact.

### Pass criteria

- Files persist; control owner explicit; viewer key private/session-bound.

### Fail criteria

- Report lost with chat/session; control handoff silent.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-13: Operate agents across machines

**User job:** See and fix suite health from Manager.

### Steps

1. Register resources/apps.
2. Break path/service/app URL.
3. Follow finding to fix.
4. Open native apps.

### Pass criteria

- Reachable/observed/controlled/needs-setup consistent with fix links.
- Setup generates valid policy.

### Fail criteria

- Health pages contradict; setup invalid; sign-in handoff unexplained.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## JOB-14: Onboard/remove teammate or agent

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

## JOB-15: Backup, upgrade, restore

**User job:** Upgrade without losing team state.

### Steps

1. Record versions/state.
2. Back up Workboard, Forge, Skillstore, Home, Gateway, Manager.
3. Upgrade and rerun smoke journey.
4. Restore/rollback and verify.

### Pass criteria

- Backup/restore receipts and version labels clear; state survives.

### Fail criteria

- Release/main truth unclear; restore untested or silent data loss.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
