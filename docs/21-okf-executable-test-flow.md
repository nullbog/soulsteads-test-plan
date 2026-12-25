---
type: "Test Plan Document"
title: "OKF executable test flow"
description: "Soulsteads test plan concept: OKF executable test flow."
tags: ["soulsteads", "test-plan", "docs", "okf", "harness"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-path: "docs/21-okf-executable-test-flow.md"
---

# OKF executable test flow

Use OKF as the executable graph, not just documentation formatting.

## Core idea

- One OKF concept per named test: `tests/<TEST-ID>.md`. Canonical journey IDs stay stable; independently scoped product variants use `PRODUCT-<PRODUCT>-<ID>` and link to their canonical journey. A variant is not another result for the same ID.
- Journey/product/checklist files remain human-readable grouping concepts.
- Frontmatter extension keys carry machine-readable execution metadata.
- Markdown body carries user job, steps, pass criteria, fail criteria, evidence, result.
- Markdown links express dependencies and related concepts.
- Harness reads the graph, topologically sorts ready tests, dispatches workers, and writes result concepts.

## Test concept frontmatter

```yaml
---
type: "Soulsteads Test Case"
title: "MGR-UI-16: Setup policy generation"
description: "Verify Manager Setup only offers valid component kinds."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-UI-16"
x-soulsteads-phase: "manager-ui"
x-soulsteads-order: 160
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-products: ["manager"]
x-soulsteads-depends-on: ["MGR-UI-15"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---
```

Before dispatch, run `python3 scripts/generate_okf_tests.py` and `python3 scripts/validate_test_graph.py`. The generated manifest includes explicit preconditions, recovery cases, pass/fail/blocked criteria, evidence, cleanup and dependencies. The graph validator checks that each source case and standalone concept agree. A human gate must remain visible even if a case has a browser/CLI automation class. A passed graph audit is not an executed product test.

## Flow

1. Harness coordinator loads OKF bundle and validates frontmatter/pass-fail.
2. Coordinator builds graph from `x-soulsteads-depends-on` links/fields.
3. Ready tests are those with dependencies passed or explicitly waived.
4. Coordinator assigns each test to scoped worker/browser/API/chat profile.
5. Worker executes steps and captures evidence.
6. Worker writes result concept under `results/<run-id>/<TEST-ID>.md` with OKF frontmatter:
   `type: Soulsteads Test Result`, status pass/fail/blocked, builds, session, evidence links, criteria results.
7. Reviewer validates evidence against pass/fail criteria.
8. Coordinator updates run index/log and release-gate summary.
9. Known failures are result concepts tagged `known-failure`; regressions are status changes between runs.

## Pass/fail model

- Pass: every pass criterion evidenced; no fail criterion observed.
- Fail: any fail criterion observed, or required pass criterion contradicted.
- Blocked: prerequisite/human gate missing; not counted as pass or product fail.
- Waived: human explicitly accepts known failure for a run; still visible.

## Why OKF helps

- Path is stable test identity.
- Frontmatter is queryable without parsing prose.
- Links make dependencies/evidence navigable by humans and agents.
- Git diff shows plan/result changes.
- Harness can run subsets by tag/phase/product/automation class.
- Workboard issues can link one-to-one to test concepts.
- Forge can schedule recurring OKF graph runs.

## Pass criteria

- Every named test has one OKF test concept with execution metadata.
- Dependencies/order/phase/automation/human gate/evidence are machine-readable.
- Result concepts preserve criteria-level pass/fail/blocked and evidence links.

## Fail criteria

- Tests only exist as prose sections with no executable metadata.
- Harness must guess order, dependencies, evidence, or pass/fail from narrative.
- Results overwrite plan concepts instead of separate run result concepts.
