---
type: "Test Plan Document"
title: "Agent Manager as onboarding control plane"
description: "Soulsteads test plan concept: Agent Manager as onboarding control plane."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/19-manager-as-onboarding-control-plane.md"
---

# Agent Manager as onboarding control plane

Expectation: if a user installs **soulsteads-agent-manager** first, Manager should help them set up everything else easily. It should not merely show an empty inventory and ask them to hand-edit policy files.

Manager's onboarding job is: **detect → recommend → install → configure → connect → verify → operate**.

## Desired first-run wizard

After owner sign-in, Manager should ask one job question:

> What do you want your team agents to do first?

Choices:

1. Chat with a coding agent — Messaging + backend + optional Telegram/Slack/Discord.
2. Coordinate shared work — Workboard + worker/reviewer identities.
3. Review PRs / triage issues — Workboard + Forge + Gateway + Skillstore + Computer/Harness recipe.
4. Run scheduled workflows — Forge + database check + sample workflow.
5. Control external actions — Gateway policy templates + scoped keys + approvals.
6. Share reviewed skills — Skillstore + Home import.
7. Operate existing Hermes/OpenClaw — detect/enroll profiles and shared gateways.
8. Just look around — demo/disposable sample or empty inventory.

Each choice becomes a checklist with time, prerequisites, permissions, and verification.

## What Manager should do automatically

### Detect

- OS/arch/glibc, service manager, ports, existing Soulsteads binaries/state.
- Hermes/OpenClaw profiles, coding-agent CLIs, model endpoints, Docker/Podman, PostgreSQL, Git, Homebrew.
- Existing Workboard/Messaging/Forge/Gateway/Skillstore/Router services and app URLs.
- Unsafe paths, missing prerequisites, version drift.

Detection must be read-only until user approves changes.

### Recommend

- Smallest useful stack for chosen job.
- What is required, optional, later, or unsupported.
- Platform/maturity/security limits before install.
- Estimated setup steps and credentials needed.

### Install

- Install pinned/checksummed releases from Software catalog.
- Distinguish staged binary, configured service, running service, verified app.
- Support CLI-only/foreground evaluation when service manager unavailable.
- Never silently compile from source when prebuilt exists.

### Configure

- Generate valid `node.toml`/`fleet.toml`/app bindings and validate before apply.
- Create state directories with private permissions.
- Configure ports/URLs, service units, MCP enrollment, native app links.
- Store secrets in Vault/secure prompts, never chat/URL/logs.
- Show diff/preview before applying policy/config changes.

### Connect identities

- Create/register human/agent identities where product supports it.
- Issue scoped keys per agent/job; label owner-only keys.
- Connect Messaging backend, Workboard agents, Gateway workloads, Skillstore roles, Router aliases.
- Explain native sign-ins that remain separate.

### Verify

- Run product-specific smoke checks, not only TCP/path presence.
- Messaging: send/receive or fixture reply.
- Workboard: create/claim/review/Done disposable issue or verify existing board.
- Forge: import/run sample workflow.
- Gateway: auto route + approval exact resubmit.
- Skillstore: submit/review/install sample skill.
- Router: alias completion + capability error.
- Computer: doctor + workspace/viewer readiness.
- Manager: health states agree across Overview/Agents/Services/Applications.

### Operate

- Attention queue: approvals, blockers, failed runs, stale services, expiring claims/keys.
- Upgrade/backup/restore/rollback/uninstall with state preservation.
- Audit export: who installed/configured/approved/revoked what.
- Repair actions: fix path/port/service/app URL/policy with preview.

## Setup recipes Manager should offer

| Recipe | Manager sets up | Verification |
|---|---|---|
| Chat wedge | Messaging, backend, Private Workspace, optional Telegram | First reply + approval/stop |
| Team board | Workboard, project, worker/reviewer, keys | Issue evidence review Done |
| PR reviewer | Workboard, Forge, Gateway GitHub policy, Skillstore skill, Computer/Harness | Sample PR review evidence |
| Release board | Workboard, Forge readiness, Gateway checks, checklist skill | Go/no-go evidence |
| Scoped API actions | Gateway routes, workload keys, approval queue | Auto + approval + revoke |
| Skill governance | Skillstore, reviewer, Home import | Submit/approve/install/rollback |
| Scheduled checker | Forge, schedule, Workboard escalation | Run + failure issue |
| Existing fleet | Hermes/OpenClaw detection/enrollment | Shared gateway impact view |

## UX rules

- Wizard progress persists; user can pause/resume.
- Every step shows: why, what changes, permission needed, verify result, undo/repair.
- No hand-edit TOML/JSON as happy path; advanced view shows generated config.
- Errors name cause, owner, fix, retry safety.
- Demo/sample data is disposable and labeled; real workspace not polluted by default.
- Manager never claims app readiness from port/path alone.
- Native app sign-in handoff is explicit until shared identity exists.

## Current gaps to close

- Empty first run and manual registration.
- Software install does not configure/start/verify runtime.
- Setup generated invalid policy for unsupported kinds on main.
- Health inconsistency and false-green app state.
- Fragmented sign-in/identity/key issuance.
- MCP enrollment next step unclear.
- No unified attention/approval queue.
- Team identity/invite/remove/audit incomplete.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
