---
type: "Test Plan Document"
title: "Run the entire test plan with Agent Harness"
description: "Soulsteads test plan concept: Run the entire test plan with Agent Harness."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/20-run-entire-test-plan-with-harness.md"
---

# Run the entire test plan with Agent Harness

Yes — but not as one giant prompt. Run it as a controlled test operation: Harness coordinates agents, each named test becomes a task with evidence, deterministic scripts do repeatable checks, browser automation drives UIs, and an independent reviewer verifies pass/fail.

## Architecture

```text
Test plan Markdown
  -> manifest builder
  -> Workboard issues / Forge workflow
  -> Harness coordinator
       -> worker agents by product/journey
       -> browser operator
       -> CLI/API operator
       -> independent reviewer
  -> evidence directory + result JSON
  -> summary report + known-failure comparison
```

## Roles

| Role | Harness profile | Permissions |
|---|---|---|
| Coordinator | Lead agent | Read plan, create/claim tasks, assign workers, aggregate results |
| Worker | Product/journey agent | Disposable workspace, allowlisted commands, browser/MCP tools |
| Browser operator | UI agent | Playwright/browser MCP, screenshots, DOM snapshots |
| Reviewer | Read-only agent | Inspect evidence, challenge pass claims, verify criteria |
| Human approver | Scott/operator | Approves installs, external actions, secrets, destructive cleanup |

Use A2A/delegation so reviewer is read-only and workers have scoped tools. Do not give one agent broad shell + all credentials.

## Manifest

Generate a machine-readable manifest from Markdown:

```bash
python3 scripts/build_test_manifest.py > reference/test-manifest.json
```

Each entry contains test ID, title, file, user job, steps, pass criteria, fail criteria, automation class, required products, evidence type, human gate.

Automation classes:

- `static`: docs/links/criteria/release truth checks.
- `cli`: install/version/help/config validation.
- `api`: Workboard/Gateway/Forge/Skillstore/Router operations.
- `browser`: UI flows, screenshots, accessibility, mobile.
- `chat`: Messaging/Telegram/Slack/Discord connector flows.
- `human`: five-second test, design partner, judgment, external account setup.
- `blocked-prereq`: Podman/Postgres/model/platform unavailable.

## Harness setup

1. Install Harness release.
2. Configure model provider directly or through Model Router alias with tool capability.
3. Create disposable test workspace containing this repo, evidence directory, and product checkouts/installs.
4. Create separate Harness configs/homes for coordinator, worker, browser operator, reviewer.
5. Grant tools individually:
   - Coordinator: read files, Workboard MCP, result writing.
   - Worker: read/write evidence, allowlisted `run_command` argv for test scripts.
   - Browser operator: browser/Playwright MCP, screenshot/DOM capture.
   - Reviewer: read-only files/evidence, no write/command approval.
6. Connect MCP servers as needed: Workboard, Forge, Skillstore, browser/Playwright, filesystem/evidence.
7. Use Gateway for external actions; never hand provider secrets to worker agents.

Example worker config shape:

```toml
id = "soulsteads-test-worker"
instructions = "Run exactly one assigned Soulsteads test. Follow steps, capture evidence, judge only against pass/fail criteria, never invent results."

[provider]
base_url_env = "HARNESS_BASE_URL"
model = "team-chat"
api_key_env = "HARNESS_API_KEY"

[grants]
workspace = "/absolute/path/to/soulsteads-test-run"
tools = ["read_file", "list_dir", "search_files", "run_command"]

[commands]
# Exact argv allowlist only; no shell expansion.
allow = [
  ["python3", "scripts/validate_pass_fail.py"],
  ["python3", "scripts/build_test_manifest.py"]
]
```

Adjust command allowlist to the actual Harness config schema/version and verify with `soulsteads-harness capabilities`.

## Execution flow

### Phase 0 — Preflight

- Record versions/builds/baseline: release, main, local fix, website.
- Validate pass/fail criteria and links.
- Check platform, model/tool capability, browser, Postgres, Podman, chat accounts.
- Mark blocked prerequisites before running.

### Phase 1 — Static and CLI

- Website/catalog/README/help/version/install-path truth.
- Manager/Workboard/Forge/Gateway/Skillstore/Router/Harness CLI checks.
- Known-failure comparison.

### Phase 2 — Disposable suite setup

- Install/start products in disposable state.
- Create worker/reviewer/observer/outsider identities.
- Seed only through UI/API/CLI, not hidden DB edits.
- Register resources/apps in Manager.

### Phase 3 — Journey batches

Run batches, one Harness session per test or small related group:

1. Discovery/onboarding/Manager-first.
2. Identity/chat/UI.
3. Shared board/skill/scheduled/sensitive action.
4. Desired team jobs/recipes.
5. Security/reliability/scale/admin.
6. Manager guided setup/web UI.
7. Release gate/design partner/launch readiness.

Add [chat routing and native enrollment](../journeys/30-chat-routing-and-settings.md), [image installation and recovery](../journeys/31-container-installation.md), [UI opt-outs and first actions](../journeys/32-web-ui-controls.md) and [local Harness workflows](../journeys/33-harness-workflows.md). Run independent variants without sharing a mutable fixture.

### Phase 4 — Evidence and review

Prepare each worker's JSON using the [run guide](24-recording-a-run.md). Each action, negative control, recovery, decision and cleanup needs a reviewed observation. A fixture failure cannot be reclassified as provider success. Keep blocked and incomplete work visible.

```sh
python3 -B scripts/run_record.py check "$record"
python3 -B scripts/run_record.py summary "$run"/records/*.json > "$run/summary.json"
```

The reviewer checks actual evidence against criteria. Keep one copy per variant in a given summary. Separate each retest by run and preserve earlier failed records.

### Phase 5 — Report

- Pass/fail/blocked counts by journey/product/severity.
- Known failures still failing, improved, regressed.
- New defects with reproduction/evidence.
- Human-gated items remaining.
- Release gate verdict.

## Human gates

Harness must stop for human approval before:

- Installing software outside disposable workspace.
- Using real chat accounts, provider credentials, GitHub write access, or external services.
- Approving sensitive Gateway actions.
- Deleting state, revoking real keys, upgrading production-like installs.
- Judging five-second/category/design-partner success.

## What Harness cannot prove alone

- Real Telegram/Slack/Discord account setup without credentials/approval.
- Computer workspace without Podman/image.
- Forge without PostgreSQL.
- Model quality without a real tool-capable model.
- Human comprehension/trust without human testers.
- Release truth if only main/source builds are tested.

## Pass criteria

- Manifest includes every named test with automation class and human gate.
- Each executed test has session ID, evidence, criteria-level result, baseline/builds.
- Reviewer independently verifies pass claims.
- Blocked/human items are explicit, not silently skipped.
- Final report compares known failures and release gate.

## Fail criteria

- One mega-session claims all tests passed without per-test evidence.
- Worker has broad shell/credentials or approves its own work.
- Browser/UI tests are judged from docs instead of live UI.
- Blocked prerequisites are marked pass/fail instead of blocked.
