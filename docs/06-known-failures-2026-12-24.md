---
type: "Test Plan Document"
title: "Known failures baseline \u2014 December 24, 2026"
description: "Soulsteads test plan concept: Known failures baseline \u2014 December 24, 2026."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/06-known-failures-2026-12-24.md"
---

# Known failures baseline — December 24, 2026

This file defines which tests **should actually fail** against the December 24, 2026 baseline, based on the live full-suite UI test, Manager/Workboard release test, web UI review, and assessment. Use it to distinguish expected failures from regressions.

Important: “Expected fail” does not mean acceptable forever. It means a tester running the plan against that baseline should record **Fail**, link evidence, and not mark the journey passed until the fix ships in the tested build.

## Baseline definitions

| Baseline | Meaning |
|---|---|
| Published release | Binaries/packages a new user installs |
| `main` | Cloned source on December 24, 2026 |
| Local fix | Prepared Manager/Workboard UX diffs, not yet merged |
| Website/catalog | Public copy/screenshots/catalog state observed December 24, 2026 |

## Tests expected to fail

| Test | Expected result | Severity | Why it should fail |
|---|---|---|---|
| WEB-01 | Fail on website | P1 | Hero still leads with individual tools before team infrastructure; “Coordinate a team” is third. |
| WEB-02 | Fail on website/catalog | P1 | Workboard described as read-only, Router as read-only, Harness as CLI only; All products/Early releases both show 09; Manager/Gateway missing or unclear in Choose by task. |
| START-01 | Fail suite-wide | P0/P1 | Install commands and prerequisites differ across surfaces; platform/systemd/PostgreSQL/Podman/model requirements can be discovered late. |
| ID-01 | Fail for Skillstore/Forge; partial elsewhere | P1 | Skillstore does not explain agent vs reviewer token; Forge token help needs primary-view treatment; several wrong-key errors lack recovery. |
| ID-02 | Fail for Forge/Gateway consistency | P1 | Reload signs out Forge/Gateway while Messaging/Workboard/Manager main/Skillstore/Router persist; difference is not explained as one suite model. |
| MSG-01 | Partial fail | P2 | Agent labeled `local`; backend/model/workspace/tool grants not obvious; tool activity unavailable; stale waiting status can remain. |
| MSG-02 | Blocked/partial | P1 | No Needs attention/approval surface visible in tested configuration; user cannot tell absent vs disabled vs elsewhere. |
| BOARD-01 | Fail on main/release | P1 | Agent registration/key issuance still CLI/local-operator discovery, not owner UI flow. |
| BOARD-03 | Fail on release; pass only with local fix for closure clarity | P1 | Approval does not mark Done; next actor vague; claim/lease state weak; local Mark done fix not merged. |
| BOARD-04 | Fail | P1 | Extra empty evidence row makes submit appear to do nothing. |
| BOARD-05 | Partial fail | P2 | Board columns overflow at 1440px; last-synced time was UTC and looked stale. |
| HOME-01 | Fail | P1/P2 | Verify output overwhelming; `passed` with `activation_ready: false`; unsafe directory error does not name ancestor/fix. |
| SKILL-01 | Fail | P1 | Empty catalog lacks submit→review→approve→install path and signed-in role; package-root rule late; confirmation failure can look silent. |
| SKILL-02 | Partial fail | P1/P2 | Review queue naming sends reviewers to Administration vs Skill review; approve/reject are expandable summaries; Home install is two-step and silent. |
| FORGE-01 | Fail | P1 | Empty Overview emphasizes health/doctor/schedule before first workflow; Workflows table hides Run behind workflow name. |
| FORGE-02 | Partial fail | P2 | Header UTC vs local detail; reload sign-out inconsistency. |
| FORGE-03 | Fail | P2 | Operations/Settings are dense raw operator surfaces needing grouping/search/plain language. |
| GATE-01 | Partial fail | P1/P2 | Missing bootstrap key error did not name file/env; policy/route authoring still host JSON/operator knowledge. |
| GATE-02 | Fail | P0/P1 | Duplicate approval rows indistinguishable; native confirm cancel silent; queue needs manual refresh/stale badge. |
| GATE-03 | Fail | P1 | Upstream failure collapses to empty 502 without safe failure category. |
| MGR-01 | Fail on release; pass with local fix | P1 | Release first run shows only Manager/filters; local first-run card not merged. |
| MGR-02 | Fail on main; pass with local fix | P0 | Setup offered ACP/Computer/Chat Connector/Skillstore Rust and generated policy rejected by `check-policy`; local fix removes unsupported kinds. |
| MGR-03 | Fail | P0/P1 | Overview path findings conflict with Applications green; Services zero counts mislead; findings lack reason/fix. |
| MGR-04 | Fail | P1 | Native apps open to separate sign-in with no identity/project hint. |
| MGR-05 | Partial fail | P2 | Software check prerequisite unclear with one machine; MCP empty state lacks enrollment next step; Vault confirm-passphrase needs verification. |
| ROUTER-01 | Fail | P1 | Tool-capability failure through text-only alias lacks plain-language alias/route reason. |
| ROUTER-02 | Partial fail | P2 | Generated operator key recovery/reset guidance needs UI clarity; read-only label conflicts with policy drafts. |
| HARNESS-01 | Partial fail | P2 | Capabilities JSON overwhelming; `/config` TUI entry unclear; goal-status `--human` error remains JSON for non-goal. |
| COMP-01 | Fail/blocked | P1 | Doctor names missing Podman but not install/preload steps; live workspace blocked without Podman/image. |
| COMP-02 | Blocked | P1 | Persistent workspace/viewer not live-verified in VM without rootless Podman/Docker and preloaded image. |
| ACP-01 | Partial fail | P2 | Cwd-outside-workspace error is clear only if user already knows grant model. |
| CHAT-01 | Partial fail | P3 | Transcript accumulation hides composer/result; needs reset/sticky composer. |
| JOURNEY-01 | Partial fail | P1 | Pieces compose, but identity/state/next-action continuity breaks across sign-ins and consoles. |
| JOURNEY-03 | Partial fail | P1 | Forge/Gateway/Workboard states require manual reconciliation; Gateway upstream success blocked by VM DNS guard. |
| JOURNEY-04 | Fail | P1 | Recovery errors are generic in places: invalid policy, empty 502, wrong key, unsafe path, missing bootstrap. |
| JOURNEY-05 | Fail | P0/P1 | Release, website, catalog, and `main` disagree about read-only/editable/installed/source-only. |
| A11Y-01 | Partial fail | P2 | Duplicate Configure/Inspect/Save labels; focus after rerender/closure needs continued verification. |
| A11Y-02 | Partial fail | P2 | Stale waiting status and duplicate accessible names can confuse assistive tech. |
| UI-01 | Fail | P1/P2 | Several empty states prove liveness without first team action; filtered-empty/stale/disconnected distinctions uneven. |
| UI-02 | Fail | P2 | Manager/Forge/Gateway/Router nav and operator density hide primary team actions; attention badges inconsistent. |
| UI-03 | Fail | P1 | Screenshots/demo/release labels lag live UI; demo buried; website claims stale. |
| UI-04 | Fail | P2 | Operator terminology appears before team outcome in Manager, Forge, Gateway, Router, Home, Harness. |
| UI-05 | Partial fail | P2 | Board overflow, long consoles, raw IDs, dense tables/settings. |
| UI-06 | Partial fail | P3 | Dark/light and console-shell consistency vary by product. |
| UI-07 | Fail | P2 | Workboard UTC sync and Forge UTC header make fresh/local state confusing. |
| MGR-ONBOARD-01/02 | Partial fail | P1 | Website Bash CLI installer, README service installer, Homebrew, and packaged paths can look interchangeable. |
| MGR-ONBOARD-03 | Fail | P1 | No-systemd/container/SSH evaluation path was not usable in live test. |
| MGR-ONBOARD-07 | Fail on release; pass with local fix | P1 | Empty console lacked first-team-tool card. |
| MGR-ONBOARD-08 | Fail on main; pass with local fix | P0 | Setup could generate invalid policy for unsupported kinds. |

## Tests expected to pass or mostly pass

| Test | Expected result | Notes |
|---|---|---|
| WEB-03 | Pass | Mobile website had no horizontal overflow. |
| MSG-01 core reply | Pass | Messaging first run/reply/reload/mobile worked; identity/execution details are the partial failure. |
| BOARD-02 | Pass on main/local | Core issue fields surfaced in local fix; verify release separately. |
| SKILL-02 core loop | Pass | Submit→approve→stage→Home import worked; queue naming/install guidance are failures. |
| FORGE-01 run detail | Pass once reached | Import/run/schedule worked; discoverability is the failure. |
| GATE-02 core approval | Pass once exact item found | Approval consumption verified; row identity/refresh are failures. |
| ROUTER-02 core separation | Pass | Inference/dashboard credentials separated; recovery/labeling are partial failures. |
| MOB-01 | Mostly pass | Tested mobile surfaces generally fit 390×844; authenticated mobile still needs full coverage. |
| SEC-01 | Mostly pass | No secrets in report/evidence; continue checking URLs/logs/audit. |

## How to use this baseline

1. Run the test.
2. If result matches expected fail, record **Fail — known baseline** with evidence and severity.
3. If a known-fail test passes, record **Pass — baseline improved** and update this file.
4. If an expected-pass test fails, treat it as regression until proven otherwise.
5. Do not close a known failure from a local fix alone; close it when the tested release/main build passes.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
