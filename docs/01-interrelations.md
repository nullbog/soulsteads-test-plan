---
type: "Test Plan Document"
title: "How the products interrelate"
description: "Soulsteads test plan concept: How the products interrelate."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/01-interrelations.md"
---

# How the products interrelate

Soulsteads is composable team agent infrastructure. A user enters through one wedge, then adds parts when the job needs shared state, review, scheduling, approvals, model routing, persistent files, or machine visibility.

## Product map

```text
PRODUCT MAP

Website / Catalog
  Job: Help a new team choose the right first tool.
  Connects to: Every repo, quickstart, release, screenshot, and guide.
  Does not do: Run agents or hold team state.

Agent Messaging
  Job: Let a person talk to an agent from Private Workspace or chat apps.
  Connects to: Harness or another ACP/backend agent; Chat Connector
    concepts/providers underneath; Manager as a registered app/resource.
  Owns: Conversation access, delivery, chat session binding.
  Does not own: Model, tools, Workboard state, or agent memory.

Chat Connector
  Job: Developer library/fixture for connecting an app to chat platforms.
  Connects to: Telegram, Slack, Discord, Mattermost, Matrix, WhatsApp,
    web fixture; ACP-style agent events.
  Owns: Provider translation and deterministic test scenarios.
  Does not own: A deployable team chat product or agent runtime.

ACP
  Job: Protocol/client library for launching and following an ACP agent.
  Connects to: Harness ACP server, Messaging backends, editors, workflow
    hosts, Chat Connector-style apps.
  Owns: Session handshake, prompt streaming, permission request handling.
  Does not own: Sandbox, model sign-in, chat platform, or team state.

Agent Harness
  Job: Run an inspectable agent session/team with tools and records.
  Connects to: Model Router or direct OpenAI-compatible model; MCP tools
    such as Workboard, Forge, Skillstore; ACP for editors/Messaging; A2A
    for peer agents; Home-generated instructions/skills.
  Owns: Session execution, tool grants, journal, goal status.
  Does not own: Shared board truth, provider credentials, or skill review.

Agent Home
  Job: Portable, editable agent identity: instructions, skills, memory
    notes, runtime config, Git history.
  Connects to: Harness, OpenCode, Pi, Codex, Claude Code; Skillstore
    installs; Manager observation.
  Owns: Files the team can read, diff, commit, and revert.
  Does not own: Live execution, chat delivery, or board state.

Model Router
  Job: One OpenAI-compatible endpoint/alias in front of model servers.
  Connects to: Harness and other model clients; local/remote inference
    backends; Manager observation/app link.
  Owns: Alias, route eligibility, capacity, health, operator dashboard.
  Does not own: Model hosting, agent tools, or team work state.

Agent Workboard
  Job: Shared team work: projects, sprints, issues, claims, evidence,
    independent review, Done.
  Connects to: Humans in browser; agents through CLI/MCP/HTTP; Harness
    goal verification; Manager app link/observation.
  Owns: Who owns the next step and what evidence was submitted.
  Does not own: Execution or verification of external outcomes.

Agent Skillstore
  Job: Reviewed, versioned team skills with provenance and rollback.
  Connects to: Worker/reviewer tokens; Home install staging; Harness
    skills; Manager observation/app link.
  Owns: Submission, review, catalog, install receipts.
  Does not own: Agent execution or Home file ownership after import.

Agent Forge
  Job: Scheduled/on-demand workflows with runs, checkpoints, evidence.
  Connects to: PostgreSQL; CLI/HTTP/MCP/dashboard; optional Harness steps;
    Manager observation/app link.
  Owns: Workflow definitions, schedules, run records, receipts.
  Does not own: Workboard lifecycle unless a workflow explicitly updates it.

Agent Gateway
  Job: Scoped external-service operations with policy, approvals, audit.
  Connects to: Worker agents with scoped keys; provider APIs with
    Gateway-side credentials; Manager observation/app link.
  Owns: Route policy, workload keys, approval queue, audit/receipts.
  Does not own: Model routing or general agent execution.

Agent Computer
  Job: Persistent Linux workspace and browser preview for agent files.
  Connects to: Agent through CLI/MCP; human through viewer/takeover;
    artifacts imported/exported by user.
  Owns: Workspace files that outlast chat, browser page preview/control.
  Does not own: Conversation memory or team board state.

Agent Manager
  Job: Private console to see where agents/tools run across machines.
  Connects to: Node policies, resources, app bindings, Software catalog,
    MCP registry, Vault, Hermes/OpenClaw/Home/Soulsteads observations.
  Owns: Inventory, reachability/observation, app links, setup guidance.
  Does not own: Native app sessions; opening an app usually starts that
    app's own sign-in unless a specific launch integration exists.

RELATIONSHIP CHAINS TO TEST

Chain A: Talk to an agent
  Website -> Messaging -> ACP/backend -> Harness -> Router -> Model
  Pass when: A person sends one message and can identify agent, backend,
  model/alias, workspace, tool boundary, progress, and completion.

Chain B: Shared team job
  Workboard issue -> Worker Home/Harness -> evidence -> Reviewer -> Done
  Pass when: Owner, worker, reviewer, next actor, criteria, evidence, and
  closure are visible without relaying chat messages.

Chain C: Reviewed skill adoption
  Skillstore submit -> Reviewer approve -> Stage -> Home import -> Harness use
  Pass when: Version, digest, reviewer, install receipt, and rollback path
  are visible before the skill affects work.

Chain D: Scheduled readiness
  Forge schedule -> Workflow run -> Evidence -> Workboard/Gateway follow-up
  Pass when: Run status, steps, output, schedule state, and next action agree
  across Forge and the receiving system.

Chain E: Sensitive external action
  Worker key -> Gateway policy -> Approval queue -> Exact resubmit -> Audit
  Pass when: Operator can distinguish the exact request, approve/deny it,
  and see consumption/failure category without seeing provider secrets.

Chain F: Model capacity
  Harness -> Router alias -> Backend model -> Tool-calling response
  Pass when: Capability errors name the alias/route and missing capability.

Chain G: Persistent agent files
  Computer workspace -> Agent creates report -> Stop -> Restart -> Human opens
  Pass when: Files survive chat/session loss and browser control handoff is
  explicit.

Chain H: Operate the suite
  Manager -> Register resources/apps -> Finding -> Fix -> Native app
  Pass when: Manager separates reachable, observed, controlled, and
  needs-setup, and every finding leads to a fix.

```

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
