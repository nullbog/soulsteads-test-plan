---
type: "Test Plan Document"
title: "Detailed test quality standard"
description: "Soulsteads test plan concept: Detailed test quality standard."
tags: ["soulsteads", "test-plan", "docs", "quality"]
timestamp: "2026-12-24T23:10:00Z"
x-soulsteads-path: "docs/22-detailed-test-quality-standard.md"
---

# Detailed test quality standard

Audit on 2026-12-24: 188 named tests, 155 unique IDs, 32 duplicate IDs, 113 shallow tests by step/criteria count. Detail must improve before Harness execution is trustworthy.

## Required detail per test

- Globally unique test ID.
- Persona/role and user job.
- Baseline: release/main/local-fix/website, exact versions/builds.
- Preconditions and fixtures/data.
- Dependencies and parallel safety.
- Step-by-step actions with expected observation after each major step.
- Positive, negative, boundary, recovery cases.
- Evidence artifacts and assertions, not just screenshots.
- Pass/fail/blocked/waived criteria.
- Severity/risk, owner, timebox, flakiness, cleanup.
- Known-failure link when expected to fail.

## OKF metadata additions

`x-soulsteads-severity`, `x-soulsteads-risk`, `x-soulsteads-fixtures`, `x-soulsteads-preconditions`, `x-soulsteads-negative-cases`, `x-soulsteads-cleanup`, `x-soulsteads-parallel-safe`, `x-soulsteads-timebox-minutes`, `x-soulsteads-known-failure`.

## Quality gates

- No duplicate IDs.
- No test with fewer than 4 steps unless static check.
- Every UI test has viewport, role, empty/loading/error/success states.
- Every API/MCP test has auth, invalid input, idempotency, audit assertions.
- Every install test has clean machine, upgrade, rollback, uninstall.
- Every chat test has provider, identity mapping, delivery failure, approval, transcript evidence.

## Pass criteria

- Quality audit shows zero duplicate IDs and shallow tests triaged.
- Harness can execute without guessing fixtures, evidence, cleanup, or severity.

## Fail criteria

- Duplicate IDs, prose-only assertions, missing negative/recovery cases, or evidence-free pass claims.
