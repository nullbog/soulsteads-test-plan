---
type: "Test Plan Concept"
title: "Soulsteads Test Plan"
description: "Soulsteads test plan concept: Soulsteads Test Plan."
tags: ["soulsteads", "test-plan", "root"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "README.md"
---

# Soulsteads Test Plan

A user-journey test plan for the full Soulsteads suite: how the products interrelate, how teams actually use them, and the pass/fail criteria for discovery, first entry, identity, shared work, reviewed skills, scheduled workflows, sensitive approvals, operations, recovery, accessibility, mobile, and release truth.

Start with the [test index](reference/test-index.md) to find the product, severity and required variants for a user job. Each numbered step has a corresponding expected result. [Record and review a test run](docs/24-recording-a-run.md) to capture actual values, missing prerequisites and independent evidence.

## Start here

1. [Overview](docs/00-overview.md)
2. [How the products interrelate](docs/01-interrelations.md)
3. [Test method](docs/02-test-method.md)
4. [Environments and roles](docs/03-environments-and-roles.md)
5. [Pass/fail and severity](docs/04-pass-fail-and-severity.md)
6. [Evidence and reporting](docs/05-evidence-and-reporting.md)
7. [Known failures baseline — December 24, 2026](docs/06-known-failures-2026-12-24.md)
8. [Desired user journeys](docs/07-desired-user-journeys.md)
9. [Capability matrix](docs/08-capability-matrix.md)
10. [Automation strategy](docs/09-automation-strategy.md)
11. [Risk and security model](docs/10-risk-and-security-model.md)
12. [Reliability and recovery](docs/11-reliability-and-recovery.md)
13. [Recipe job kits](docs/12-recipe-job-kits.md)
14. [UI experience principles](docs/13-ui-experience-principles.md)
15. [Chat app integration](docs/14-chat-app-integration.md)
16. [Install and onboarding funnel](docs/15-install-and-onboarding-funnel.md)
17. [Expected features by product](docs/16-expected-features-by-product.md)
18. [User challenges and friction](docs/17-user-challenges-and-friction.md)
19. [Manager-first onboarding journey](docs/18-manager-first-onboarding-journey.md)
20. [Agent Manager as onboarding control plane](docs/19-manager-as-onboarding-control-plane.md)
21. [Run the entire test plan with Agent Harness](docs/20-run-entire-test-plan-with-harness.md)
22. [OKF executable test flow](docs/21-okf-executable-test-flow.md)
23. [Detailed test quality standard](docs/22-detailed-test-quality-standard.md)
24. [Per-product acceptance matrix and evidence gates](docs/23-product-ui-acceptance-matrix.md)
25. [Record and review a test run](docs/24-recording-a-run.md)

## User journeys

- [Discovery and first entry](journeys/01-discovery-and-first-entry.md)
- [Identity and recovery](journeys/02-identity-and-recovery.md)
- [Talk to an agent](journeys/03-talk-to-an-agent.md)
- [Shared team job](journeys/04-shared-team-job.md)
- [Reviewed skill adoption](journeys/05-reviewed-skill-adoption.md)
- [Scheduled readiness](journeys/06-scheduled-readiness.md)
- [Sensitive external action](journeys/07-sensitive-external-action.md)
- [Operate the suite](journeys/08-operate-the-suite.md)
- [Persistent workspace](journeys/09-persistent-workspace.md)
- [Recovery, privacy, and release truth](journeys/10-recovery-privacy-and-release-truth.md)
- [UI quality and consistency](journeys/11-ui-quality-and-consistency.md)
- [Desired team jobs](journeys/12-desired-team-jobs.md)
- [Security and abuse](journeys/13-security-and-abuse.md)
- [Reliability and recovery](journeys/14-reliability-and-recovery.md)
- [Scale and concurrency](journeys/15-scale-and-concurrency.md)
- [Admin lifecycle](journeys/16-admin-lifecycle.md)
- [Install and onboarding](journeys/17-install-and-onboarding.md)
- [Chat app integration](journeys/18-chat-app-integration.md)
- [UI experience](journeys/19-ui-experience.md)
- [Feature expectations](journeys/20-feature-expectations.md)
- [Manager-first onboarding](journeys/21-manager-first-onboarding.md)
- [Manager guided setup](journeys/22-manager-guided-setup.md)
- [Agent Manager web UI](journeys/23-manager-web-ui.md)
- [Harness test runner](journeys/24-harness-test-runner.md)
- [Contracts and protocols](journeys/25-contracts-and-protocols.md)
- [Upgrade backup observability](journeys/26-upgrade-backup-observability.md)
- [Detailed UI state matrix](journeys/27-detailed-ui-state-matrix.md)
- [Docs examples and support](journeys/28-docs-examples-and-support.md)
- **[UI-first acceptance: curl, Tailscale, Manager and real product jobs](journeys/29-ui-first-acceptance.md)**
- [Chat links, reply policy, ordinary settings and native Harness](journeys/30-chat-routing-and-settings.md)
- [Standalone images, bundled clients and the single-container suite](journeys/31-container-installation.md)
- [Web UI defaults, opt-outs and user actions](journeys/32-web-ui-controls.md)
- [Harness workflows on real local models](journeys/33-harness-workflows.md)
- [Native background work and reviewed goals on local and hosted models](journeys/35-harness-background.md)
- [Connector package and reviewed private model setup](journeys/36-connector-package-private-model.md)
- [Scoped native chat controls and recoverable Harness work](journeys/37-scoped-chat-and-harness-work.md)
- [Harness route checks, named children and recoverable controls](journeys/38-harness-route-and-recoverable-controls.md)
- [Chat Connector release and crates.io qualification](journeys/39-connector-release.md)
- [Native package dependency notices](journeys/40-native-notices.md)
- [Check configuration before starting services](journeys/41-configuration-checks.md)

## Product test pages

- [Website](products/website.md) · [Messaging](products/messaging.md) · [Chat Connector](products/chat-connector.md) · [ACP](products/acp.md)
- [Harness](products/harness.md) · [Home](products/home.md) · [Model Router](products/model-router.md)
- [Workboard](products/workboard.md) · [Skillstore](products/skillstore.md) · [Forge](products/forge.md)
- [Gateway](products/gateway.md) · [Manager](products/manager.md) · [Computer](products/computer.md)

## Run checklists

- [Smoke test](checklists/smoke-test.md)
- [Full-suite run](checklists/full-suite-run.md)
- [Release gate](checklists/release-gate.md)

## Reference

- [Test index](reference/test-index.md)
- [Coverage matrix](reference/coverage-matrix.md)
- [Glossary](reference/glossary.md)
- [Test case template](templates/test-case.md)
- [Defect template](templates/defect.md)
- [Result summary template](templates/result-summary.md)

## Result rule

**Pass** means the user completes the job and understands identity, state, next action, evidence, and recovery without reading source code. **Fail** means the job cannot complete, the primary action is hidden, state is misleading, credential/recovery is unclear, generated config is invalid, an approval target is ambiguous, work is lost, or website/live behavior disagree. **Blocked** means a prerequisite is unavailable; blocked is not pass.

## Validation

Run `python3 scripts/validate_pass_fail.py` to verify every Markdown file and named test has pass/fail criteria. Run `python3 scripts/validate_okf.py` to verify the OKF bundle root and concept frontmatter. Generate concepts with `python3 scripts/generate_okf_tests.py`, then run `python3 scripts/validate_test_graph.py` to check unique test IDs, complete index, source/concept parity for fixture/action/negative/pass/fail/blocked/evidence/cleanup, human gates and acyclic dependencies, and zero shallow sections. These are **plan checks**, not runtime product passes. Run `python3 scripts/test_dispatch_readiness.py` for metadata-only readiness regressions; the coordinator must separately verify real, scoped fixture/preflight receipts before assigning workers.

## Pass criteria

- Repository structure, links, test index, and coverage matrix are complete and current.
- Every named test/checklist/doc/template/reference file contains pass and fail criteria.

## Fail criteria

- Any file lacks pass/fail criteria, links break, or index/coverage omits named tests.
- Known failures are presented as passes without retest evidence.
