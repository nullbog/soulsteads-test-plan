---
type: "Test Plan Document"
title: "Automation strategy"
description: "Soulsteads test plan concept: Automation strategy."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/09-automation-strategy.md"
---

# Automation strategy

Automate the boring proof, keep humans for judgment.

## Layers

1. **Unit/contract:** policy validation, capability checks, state transitions, permission denial, expiry/revocation.
2. **API/CLI integration:** Workboard claim/review, Gateway approval consumption, Skillstore submit/approve/install, Forge import/run/schedule, Router alias errors.
3. **Browser smoke:** sign-in, first-run empty state, primary action, reload/session, mobile viewport, keyboard focus.
4. **Cross-product journey:** JOB-01 through JOB-15 with mock model and disposable state.
5. **Manual judgment:** five-second category test, terminology, screenshot truth, design-partner pilot.

## Fixtures

- Mock OpenAI-compatible model with text/tools/streaming/error modes.
- Disposable worker/reviewer/observer/outsider identities.
- Sample skill package with valid and invalid roots.
- Forge release-readiness workflow.
- Gateway public-read and approval-required routes.
- Workboard project/sprint/issue seed created through UI/API, not hidden DB edits.
- Manager policy with reachable, missing-path, wrong-port, and unsupported-kind cases.

## Automation pass rules

- Tests must name product version/build and baseline.
- Screenshots are evidence, not assertions by themselves.
- Flaky async tests must expose server state, not only wait longer.
- Secrets must be generated per run and redacted in logs.
- A known-failure test that starts passing must update the baseline.

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
