---
type: "Test Plan Document"
title: "Per-product acceptance matrix and evidence gates"
description: "An observable first-value and recovery contract for every supported Soulsteads product."
tags: ["soulsteads", "test-plan", "docs", "ui", "product-coverage"]
timestamp: "2026-12-24T23:56:00Z"
x-soulsteads-path: "docs/23-product-ui-acceptance-matrix.md"
---

# Per-product acceptance matrix and evidence gates

Use this as a **user-perspective release gate**, not a list of presumed features. Test the published binary or package first, then exact main/dev/candidate as an independent lane. A product unavailable in a particular platform or release needs an explicit reason. Source-only screenshots, a successful process start, package receipts, and browser emulation cannot stand in for installed first use, real remote access, a useful task, or a physical-device result.

For each row, start with a clean disposable account/host, follow the real product documentation, record exact commands and dependencies, and collect version **and** exact commit or installed executable digest. For each supported dashboard, verify actual first login, wrong-input recovery, logout, reload, relogin and restart with durable state; run a primary action via desktop and mobile, plus documented private network access when supported. Use physical Android/foldable evidence separately from viewport emulation. A tool which only ships a CLI or library should not be classified as lacking a promised GUI. Never test a real third-party account or change actual host/tailnet privileges without explicit approval.

| Product | Before install / setup | First useful result | Detailed acceptance paths | Recovery and evidence |
|---|---|---|---|---|
| **Soulsteads website / README** | Real live page and release-linked documentation, public/preview claims and correct platform | A fresh person identifies the team-agent value, chooses an appropriate standalone product and copies its documented installer | [Discovery](../tests/PRODUCT-WEBSITE-WEB-01.md), [choose by task](../tests/PRODUCT-WEBSITE-WEB-02.md), [human friction](../tests/UI-ACCEPT-20.md) | Actual URL, screenshot, tester words, link/receipt comparison; distinguish human from automated review. |
| **Agent Manager** | Published service vs CLI product path; local user session and supported OS, exact artifact, expected sign-in | Local console, one explicitly enrolled test resource, correct status; stage/install/configure and use another real product via supported flow | [Install](../tests/UI-ACCEPT-01.md), [private Tailscale access](../tests/UI-ACCEPT-04.md), [remote native apps](../tests/UI-ACCEPT-05.md), [first machine](../tests/UI-ACCEPT-06.md), [product install](../tests/UI-ACCEPT-07.md), [Setup/Vault/lifecycle](../tests/UI-ACCEPT-08.md), [Manager UI](../journeys/23-manager-web-ui.md) | Exact binary path/digest, local/console scope, enrollment IDs, preview/cancel, service/application health, actual native first use. Missing feature remains target gap. |
| **Agent Messaging** | Supported actual backend/model/CLI, local Workspace, independently configured connector where used | Actual first reply; model/backend changes commit visibly and correctly; long turn stops; official-client test message and reply stay in same thread | [Web controls](../tests/UI-ACCEPT-09.md), [official chat apps](../tests/UI-ACCEPT-10.md), [chat lanes](../journeys/18-chat-app-integration.md), [identity](../tests/UI-ACCEPT-03.md) | Transcript/session IDs, actual reply, slash selection outcome, stopped state, reload/restart, wrong configuration recovery, official client screenshots; simulator separate. |
| **Agent Harness** | Published CLI or labeled source, exact model endpoint and scoped fixture workspace | TUI first harmless reply, visible provider/model and execution/tool state, resume durable session; bounded delegated task verified independently | [Harness first use](../tests/UI-ACCEPT-17.md), [autonomy](../tests/UI-ACCEPT-21.md), [runner execution](../journeys/24-harness-test-runner.md) | PTY/terminal transcript, profile/ref, actual effect/artifact and resume evidence, no invented web interface. |
| **Agent Workboard** | Installed standalone instance, valid supported DB/owner setup and separate fixture roles | Create specific issue, claim/work/evidence, separate review and explicit Done | [Reviewed completion](../tests/UI-ACCEPT-11.md), [create issue](../tests/PRODUCT-WORKBOARD-BOARD-02.md), [evidence validation](../tests/PRODUCT-WORKBOARD-BOARD-04.md) | Same issue and role IDs, evidence digest, actual approval/Done and restart; mobile review, empty/validation/concurrency recovery. |
| **Agent Skillstore** | Installed stable/preview separately identified, actual registry, documented user/reviewer identities | Harmless skill submitted, reviewed, approved exact version and used from an independent Home | [Skillstore/Home](../tests/UI-ACCEPT-13.md), [review contract](../tests/CONTRACT-04.md) | Version, digest, review outcome, actual installed file and registry reload/restart. Stable Python vs Rust preview and actual owner enrollment independently qualified. |
| **Agent Forge** | Actual service plus dedicated disposable PostgreSQL, documented fixture workflow | Real run with completed steps and expected output, linked scheduled occurrence separately verified | [Run/schedule](../tests/UI-ACCEPT-14.md), [operator screens](../tests/PRODUCT-FORGE-FORGE-03.md), [workflow contract](../tests/CONTRACT-02.md) | Workflow/run/schedule IDs, actual result digest/step states, retry/failure/pause, restart and role. Import/schedule creation not completion. |
| **Agent Gateway** | Actual local Gateway instance, fixture-only scope/roles, benign local response service and explicitly authorized synthetic decisions | Inspect exact benign pending request, cancel/deny without effect, explicitly approve different permitted fixture and verify one result | [Decision UI](../tests/UI-ACCEPT-15.md), [policy contract](../tests/CONTRACT-03.md) | Request/decision/receipt identity, actual local fixture outcome count, expiry/failure recovery and audit. No real third-party effects or permission expansion. |
| **Model Router** | Actual Router local instance, independently seeded deterministic provider endpoints, supported route/alias configuration | Harmless request via correct alias maps to expected fixture marker; visible policy and health agree | [Actual route](../tests/UI-ACCEPT-12.md), [provider contract](../tests/CONTRACT-05.md) | Alias/route, actual marker and trace, saved/canceled draft, failed fixture recovery, dashboard/inference credential roles distinct. |
| **Agent Computer** | Supported Linux host with actual supported rootless engine, test image and real guest browser/desktop when advertised; optional KVM separately | Real isolated workspace report persists; watch exact managed browser tab; human takeover then explicit return and agent resumes same page | [Real browser and desktop](../tests/UI-ACCEPT-16.md), [prerequisite guidance](../tests/PRODUCT-COMPUTER-COMP-01.md) | Actual guest launch, workspace/tab marker, control/return ownership evidence, report digest and supported restart; blocked guest browser not replaced by static or desktop proof. |
| **Agent Home** | Approved supported CLI/package, test Home and reviewed fixture skill version | Create/verify portable Home and use exact approved skill from local test agent | [Skill/Home](../tests/UI-ACCEPT-13.md), [CLI first use](../tests/UI-ACCEPT-17.md), [migration](../tests/DOC-DETAIL-04.md) | Home path/manifest and skill digest, error/rollback and retained instructions. No claim of automatic live history/import of secrets. |
| **ACP** | Exact supported CLI/library or clearly labeled preview; configured local fixture workspace and profile | Ordinary bounded local session exchange through documented example | [CLI and libraries](../tests/UI-ACCEPT-17.md), [ACP product boundary](../tests/PRODUCT-ACP-ACP-01.md) | Actual fixture request/result, exact workspace, ordinary cancellation/resume where supported, no invented web console. |
| **Chat Connector** | Actual SDK/example/test bench or source as documented, supported fixture transport; real official-client lane only through independently authorized integration | Actual harmless fixture exchange with distinct identity/channel mapping | [CLI and libraries](../tests/UI-ACCEPT-17.md), [connector contract](../tests/CONTRACT-07.md), [official-client lanes](../journeys/18-chat-app-integration.md) | Fixture request/result and delivery state; do not call SDK fixture real provider proof. |
| **Forge Plugins** | Version-pinned configured example in Forge source or documented manifest fixture; no assumed published plugin package | Review the two distinct extension concepts, run explicitly configured harmless offline collector when actual Forge is available | [CLI/source example](../tests/UI-ACCEPT-17.md), [Forge workflow](../tests/UI-ACCEPT-14.md) | Exact source/ref and fixture report/receipt when run; no invented installed catalog, real external action or release authorization. |

**Scope limitation:** Agent Voice is excluded from the present acceptance run; do not assign it a synthetic pass or invent an installer/UI. Add a distinct lane when a supported, authorized testable product is in scope.

## Run evidence required for each claimed product/platform

Fill one row per actual run, **not per desired capability**. Expand a row with distinct release/source, local/remote, physical/emulated, and stable/preview lanes as needed. Make missing prerequisites explicit so an agent knows when it can proceed independently and when human input is truly necessary.

| Run field | Record |
|---|---|
| Test identity | ID, canonical/variant, date and reviewer; release scope and expected result before execution |
| Runtime provenance | Repo/ref/asset checksum, actual binary path/digest, OS/arch and dependency versions, browser/device/viewport, actual host/runtime and role (redacted) |
| Starting state | Clean or seeded; fixture object IDs and whether approved test account/network/setup exists |
| Action | Exact documented entrypoint and user actions, elapsed time, required manual operator handoffs, actual observation after each step |
| Outcome | Real first use: ordinary successful reply, issue, review, run, route marker, receipt, workspace or CLI result; match exact fixture and role |
| Recovery | One relevant ordinary error/missing prerequisite; observed reason, non-destructive correction or clear blocked result; reload/relogin/restart persistence where relevant |
| Evidence | Actual blank/sanitized UI captures and supporting state/receipt; record separate official client, physical phone and remote access proof |
| Decision | Pass / Fail / Blocked; exact failed step, actual vs expected, reproducible fixture, scope/severity and next action, independent review |

### Measure human effort, not just binary success

Record elapsed minutes to first useful result, number of sign-ins, shell escapes, manual copy/paste and unexplained steps, number of approvals and agent interruptions, and first failure/recovery duration. Report the observed values and compare like-for-like builds. Do not fabricate a target runtime or tester feedback when tests are blocked. A productive autonomous run should complete the granted reversible work, preserve checkpoints and interrupt once for a real consequential decision, not repeatedly ask the operator to continue. See [autonomy](../tests/UI-ACCEPT-21.md).

## Pass criteria

- Every in-scope product and supported claimed surface has exact-build first-use, relevant UI/CLI, recovery and evidence rows, or an explicitly documented missing/blocked lane.
- Published/source, installed/configured/running/first use, local/private remote, simulator/official client and emulation/physical evidence are not conflated.
- A human or scoped tester can execute the linked acceptance cases and report actual result, status, elapsed time and blockers; an independent reviewer can inspect the recorded evidence.

## Fail criteria

- Any claimed product/platform first-use pass lacks an actual result or exact provenance, or a source-only feature is promoted as installed/released.
- An unsupported or blocked requirement is silently counted as pass, or private access and product authentication are bypassed for the sake of a screenshot.
- A package receipt, reachable port, mocked UI, plan, or autonomous agent assertion alone is presented as complete user value.
