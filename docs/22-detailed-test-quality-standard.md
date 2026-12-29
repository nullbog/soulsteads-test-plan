---
type: "Test Plan Document"
title: "Detailed test quality standard"
description: "Soulsteads test plan concept: Detailed test quality standard."
tags: ["soulsteads", "test-plan", "docs", "quality"]
timestamp: "2026-12-24T23:10:00Z"
x-soulsteads-path: "docs/22-detailed-test-quality-standard.md"
---

# Detailed test quality standard

The [generated index](../reference/test-index.md) counts current actions and named execution variants. Each case identifies the products, tester role and severity. The [run guide](24-recording-a-run.md) explains how to document actual behavior and require evidence for each row. The validator rejects stale cases and indexes, missing fixture rules, reordered outcomes, placeholder outcomes and mismatched counts.

Audit on 2026-12-24: 188 named tests, 155 unique IDs, 32 duplicate IDs, 113 shallow tests by step/criteria count. Detail must improve before Harness execution is trustworthy.

The later 2026-12-24 source audit at `5050c665` found 214 named sections, 181 unique legacy IDs, 32 duplicated IDs and 136 shallow sections. [UI-first acceptance](../journeys/29-ui-first-acceptance.md) adds 21 independently identified, detailed cases. The 33 product-page variants that overlapped canonical journey IDs now have their own `PRODUCT-<PRODUCT>-<ID>` IDs and links to the original journey. No cases are removed: 235 named sections, 235 unique IDs. All 24 Manager UI and six common UI-state sections were expanded into fixture-specific actions, criteria, blocked states and evidence. The second pass expanded all 108 remaining audit-flagged cases, then added missing fixture, negative/recovery, blocked, evidence and cleanup sections to the remaining 76 older nonshallow cases. The December 24 audit reported **0 duplicate IDs, 0 shallow sections** across 235 cases, and the graph validator checks all required sections and explicit human-gate/class correspondence. This is documentation and structural validation, not actual execution or human usability qualification. The quality audit measures plan structure, not a product pass. A full-suite UI run must retain blocked rows, record the actual release/source asset and finish each required user-visible action before marking the gate passed.

On December 29 the original 235 cases gained 1,213 numbered expected results. The manifest keeps the original fields and exposes each action and its matching outcome under `observations`. The audit counts actions and results separately. Validation compares the full generated concept, including its execution metadata, to its source.

## Required detail per test

- Globally unique test ID.
- Persona/role and user job.
- Baseline: release/main/local-fix/website, exact versions/builds.
- Preconditions and fixtures/data.
- Dependencies and parallel safety.
- Pair every numbered action with a separately numbered, observable outcome under `### Expected results`. Record the value actually seen in the run, including failures and blockers.
- Positive, negative, boundary, recovery cases.
- Evidence artifacts and assertions, not just screenshots.
- Pass/fail/blocked/waived criteria.
- Severity/risk, owner, timebox, flakiness, cleanup.
- Known-failure link when expected to fail.

## Proposed optional metadata

`x-soulsteads-risk`, `x-soulsteads-fixtures`, `x-soulsteads-preconditions`, `x-soulsteads-negative-cases`, `x-soulsteads-cleanup`, `x-soulsteads-parallel-safe`, `x-soulsteads-timebox-minutes`, `x-soulsteads-known-failure`.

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
