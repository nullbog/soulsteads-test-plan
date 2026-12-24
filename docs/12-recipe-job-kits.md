---
type: "Test Plan Document"
title: "Recipe job kits"
description: "Soulsteads test plan concept: Recipe job kits."
tags: ["soulsteads", "test-plan", "docs"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "docs/12-recipe-job-kits.md"
---

# Recipe job kits

A recipe is a packaged job on composable infrastructure. Each kit should include trigger, permissions, state, UI, lifecycle, evidence, and stop condition.

## Kit template

- Job name and persona
- Trigger
- Inputs/outputs
- Products composed
- Permission policy
- Human approval points
- Evidence/receipts
- Failure/escalation path
- Install/run/verify steps
- Known limits

## Priority kits

1. Autonomous PR reviewer
2. Release readiness board
3. Issue triage
4. Scoped GitHub/API actions
5. Scheduled docs/dependency checker
6. Support draft with human send
7. Incident evidence collector
8. Shared skill governance

## Pass criteria

- The behavior described here is proven by linked named tests with evidence on the stated build/baseline.
- Limits, prerequisites, and failure branches are explicit.
- A new tester can execute the related tests without inventing steps or criteria.

## Fail criteria

- Described behavior is aspirational but presented as shipped.
- Related tests are missing, blocked without owner, or fail against the baseline.
- User must relay context manually, share broad credentials, or guess identity/next actor.
