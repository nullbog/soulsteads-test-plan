---
type: "Test Plan Document"
title: "Desired user journeys"
description: "Soulsteads test plan concept: Desired user journeys."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/07-desired-user-journeys.md"
---

# Desired user journeys

This document defines how Soulsteads **should** work from the user's point of view. It is not a feature list. Each journey starts with a job a person or team already wants done, then names the ideal flow, the Soulsteads pieces involved, the evidence that proves success, and the gaps that make the journey fail today.

Core idea: **personal agents help one person; Soulsteads helps a team run agents on shared work.** A packaged assistant is fine when the job is conversational. Soulsteads should win when the job needs its own trigger, permissions, state, UI, lifecycle, approvals, and audit evidence.

## Journey principles

1. **Start with one job, not the whole suite.** A user should install one wedge and get value before learning every product.
2. **Shared work needs shared state.** Chat alone is not ownership. Workboard/Forge/Gateway receipts should show who owns the next step.
3. **Agents should not inherit broad credentials.** Gateway scopes operations; approvals cover sensitive actions; revocation is per agent/job.
4. **Evidence beats vibes.** Every completed job links criteria, output, tests/checks, skill/model version, approvals, and receipts.
5. **Human attention is scarce.** Messaging/Needs attention should escalate only decisions, blockers, and approvals.
6. **Runtime is replaceable.** Home/Skillstore/Workboard/Gateway should survive swapping Harness, Codex, Claude Code, OpenCode, Pi, Hermes, or OpenClaw.
7. **Operator truth must be plain.** Manager should say reachable, observed, controlled, or needs setup — with a fix.
8. **Release truth is part of UX.** Website, README, screenshots, help, and live UI must describe the same build.

## Personas

| Persona | Wants | Fears |
|---|---|---|
| Solo builder | One agent in chat today, team structure later | Homework before first value |
| Engineering lead | PR review, release readiness, issue triage | Agent with broad repo/prod credentials |
| Maintainer | Triage, docs drift, dependency review | Noise, wrong verdicts, maintainer burnout |
| Platform/operator | Scoped access, approvals, audit, fleet health | Shared keys, invisible actions, broken services |
| Support lead | Draft replies with approval | Agent sending wrong customer message |
| Incident responder | Fast evidence collection and safe actions | Unapproved prod changes |
| Team admin | Invite/remove people and agents, backup/restore | Orphan keys, lost state, unclear roles |

## Desired journeys

### 1. “Let me talk to my coding agent from chat”

Ideal flow: install Messaging → connect existing agent/backend → sign in → send message → see progress/tool activity → reply persists → approval only when needed.

Pieces: Messaging, ACP/Chat Connector, Harness or existing coding agent, Router optional, Manager optional.

Success evidence: first reply, agent/backend/model/workspace visible, reload persistence, stop/cancel, approval state.

Current gap: Messaging is strongest first run, but agent identity/execution boundary and approval absence need clarity.

### 2. “Give our team agents a shared board”

Ideal flow: create project → invite/register humans/agents → create issue with criteria → agent claims → evidence submitted → reviewer approves/requests changes → Done.

Pieces: Workboard, Messaging notifications, Harness/Home agents, Manager links.

Success evidence: owner/worker/reviewer/next actor, claim lease, criteria, evidence, review decision, metrics.

Current gap: agent registration/key issuance is CLI-first; claim/lease and closure clarity need work.

### 3. “Run an autonomous PR reviewer”

Ideal flow: PR event/manual trigger → Forge run → Workboard task claimed → isolated Computer checkout → reviewed PR skill → Harness/model analysis → Gateway-scoped GitHub read/comment → human escalation for sensitive verdict → evidence receipt.

Pieces: Forge, Workboard, Computer, Skillstore, Home, Harness/ACP, Gateway, Messaging, Router, Manager.

Success evidence: commit reviewed, findings by severity/file/line, tests run, skill/model version, Gateway receipts, verdict, links to run/task.

Current gap: recipe/templates and unified trigger/approval/evidence flow are not packaged as one job.

### 4. “Prepare a release without chaos”

Ideal flow: release board created → checklist skill assigned → Forge readiness workflow scheduled/run → Gateway checks build/deploy status → blockers escalate → reviewer approves → release evidence archived.

Pieces: Workboard, Skillstore, Forge, Gateway, Messaging, Manager.

Success evidence: checklist state, workflow run, approval receipts, blocker owner, final go/no-go decision.

Current gap: Forge/Workboard/Gateway state reconciliation is manual.

### 5. “Triage issues while maintainers sleep”

Ideal flow: new issue → triage agent labels/summarizes → duplicates linked → reproduction evidence attached → maintainer approves response/closure → audit trail.

Pieces: Forge trigger, Workboard, Gateway GitHub operations, Skillstore triage skill, Messaging escalation.

Success evidence: label rationale, duplicate links, repro steps, suggested reply, maintainer decision.

Current gap: policy templates and GitHub operation recipes needed.

### 6. “Let an agent act externally, but only within bounds”

Ideal flow: operator defines route/policy → worker gets scoped key → routine action auto-runs → sensitive action waits approval → exact request approved/denied → audit receipt → revoke anytime.

Pieces: Gateway, Messaging/Manager approval surface, Workboard evidence.

Success evidence: workload, destination, method, expiry, approval ID, decision, consumption, failure category.

Current gap: approval rows indistinguishable, queue refresh/stale state, opaque upstream 502.

### 7. “Share skills like code”

Ideal flow: author submits skill → reviewer sees diff/provenance → approve version → agents install pinned version → rollback if bad → evidence cites skill version.

Pieces: Skillstore, Home, Harness, Workboard.

Success evidence: version, digest, reviewer, diff, install receipt, rollback path.

Current gap: queue naming, identity/role, guided Home install, explicit approve actions.

### 8. “Schedule recurring agent work”

Ideal flow: choose workflow template → set schedule/timezone → check timing → run evidence each time → failures create board issue/attention item → pause/delete safely.

Pieces: Forge, Workboard, Messaging, Gateway, Router.

Success evidence: next due local time, run steps/output, failure owner, schedule state.

Current gap: first workflow discoverability, Operations density, session/time consistency.

### 9. “Draft support replies, humans send”

Ideal flow: support ticket arrives → agent drafts using reviewed skill → sensitive/customer-impacting reply needs approval → human edits/sends → outcome recorded.

Pieces: Chat Connector/Messaging, Skillstore, Gateway for ticket system, Workboard queue.

Success evidence: draft, sources, confidence, approval/edit history, sent receipt.

Current gap: packaged support recipe and approval queue unification.

### 10. “Respond to an incident with evidence”

Ideal flow: alert creates incident task → agent collects logs/status through scoped Gateway routes → Computer workspace holds artifacts → human approves remediation → timeline exported.

Pieces: Workboard, Gateway, Computer, Forge, Messaging, Manager.

Success evidence: timeline, commands/actions approved, artifacts, final decision, audit export.

Current gap: audit export, notifications/escalation, policy templates.

### 11. “Keep docs and dependencies from drifting”

Ideal flow: scheduled checker compares docs/code/deps → creates issue with evidence → agent proposes patch → reviewer approves → PR/comment through scoped Gateway.

Pieces: Forge, Skillstore checker skill, Computer, Workboard, Gateway.

Success evidence: drift evidence, proposed change, tests, reviewer decision.

Current gap: recipes/templates and scheduled-to-board handoff.

### 12. “Produce a report I can retrieve tomorrow”

Ideal flow: user gives files/prompt → agent works in Computer workspace → report saved → stop session → restart/open report → human takes browser control and hands back.

Pieces: Computer, Messaging/Harness, Home, Manager.

Success evidence: persistent files, viewer identity/control state, artifact export.

Current gap: Computer prerequisites/viewer trust states and live verification.

### 13. “Operate agents across machines”

Ideal flow: Manager shows machines/resources/apps → finding explains cause/fix → operator opens native app with sign-in expectation → service control only where enrolled → health consistent everywhere.

Pieces: Manager, all native apps, Vault, Software, MCP Registry.

Success evidence: reachable/observed/controlled/needs-setup states agree; setup generates valid policy; app handoff clear.

Current gap: health inconsistency, invalid Setup kinds on main, fragmented sign-in.

### 14. “Onboard or remove a teammate/agent safely”

Ideal flow: invite human/agent → assign role/project/policy → issue scoped keys → first job checklist → remove/revoke → audit shows access ended.

Pieces: Workboard, Gateway, Skillstore, Manager, Messaging.

Success evidence: role, keys, projects, approvals, revocation receipt, orphan-access check.

Current gap: identity/roles/invitations/removal/password reset are not unified.

### 15. “Upgrade, back up, restore without fear”

Ideal flow: operator sees version/state → backup → upgrade → verify journeys → rollback/restore → evidence state survived.

Pieces: Manager Software, Forge backup, Workboard DB, Skillstore registry, Home Git, Gateway policy/audit.

Success evidence: version matrix, backup receipt, restore test, release/main labels.

Current gap: team deployment/backup/restore/upgrade guide and release truth.

## What “good” feels like

- First value in minutes, not after learning thirteen repos.
- One obvious next action on every empty state.
- Identity and role visible in every console.
- Approvals are exact, distinguishable, and auditable.
- Evidence is attached to the job, not buried in chat.
- Failure copy names owner and fix.
- Mobile can approve, review, and check status.
- Keyboard/screen-reader users can complete primary actions.
- Website promises match the build a user installs.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
