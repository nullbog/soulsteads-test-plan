---
type: "Test Plan Document"
title: "OKF executable test flow"
description: "Soulsteads test plan concept: OKF executable test flow."
tags: ["soulsteads", "test-plan", "docs", "okf", "harness"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-path: "docs/21-okf-executable-test-flow.md"
---

# OKF executable test flow

The Markdown sources define a graph for a coordinator. The scripts generate the graph, check fixture declarations and summarize supplied evidence. Running the scripts alone does not run the products. See [Record and review a test run](24-recording-a-run.md) for the executable reporting commands.

## Core idea

- One OKF concept per named test: `tests/<TEST-ID>.md`. Canonical journey IDs stay stable; independently scoped product variants use `PRODUCT-<PRODUCT>-<ID>` and link to their canonical journey. A variant is not another result for the same ID.
- Journey/product/checklist files remain human-readable grouping concepts.
- Frontmatter extension keys carry machine-readable execution metadata.
- Markdown body carries user job, steps, pass criteria, fail criteria, evidence, result.
- Markdown links express dependencies and related concepts.
- A coordinator can read the graph, order ready tests and assign each named variant to a qualified worker.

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
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---
```

Before dispatch, run `python3 scripts/generate_okf_tests.py` and `python3 scripts/validate_test_graph.py`. The generated manifest includes explicit preconditions, recovery cases, pass/fail/blocked criteria, evidence, cleanup and dependencies. The graph validator checks that each source case and standalone concept agree. A human gate must remain visible even if a case has a browser/CLI automation class. A passed graph audit is not an executed product test.

## Flow

1. Harness coordinator loads OKF bundle and validates frontmatter/pass-fail.
2. Coordinator builds graph from `x-soulsteads-depends-on` links/fields.
3. Check the recorded fixture and prerequisite receipts for the exact requested case/build/role/route/device lane, in addition to passed or explicitly waived ordering dependencies and required human approval. An approved gate or empty dependency array never proves fixture readiness.
4. Coordinator assigns each test to scoped worker/browser/API/chat profile.
5. Worker executes steps and captures evidence.
6. Worker writes one private JSON record for each case and variant, with its scope, receipts, observations, checks and redacted evidence links.
7. Reviewer validates evidence against pass/fail criteria.
8. Coordinator updates run index/log and release-gate summary.
9. Link known defects and compare separate runs for regressions.

## Before assigning a worker: evidence-backed fixture readiness

The graph determines ordering, not whether an environment is capable of executing a case. An empty dependency array allows independent fixtures to be prepared in parallel; it does **not** mean the case can run without prerequisites. Each case needs a reviewed `case-preflight` receipt that checks its narrative prerequisites, platform, exact build, test roles, selected route/device and isolation. Before assignment, compare the requested scope with actual reviewed receipts; if any required preflight, gate, dependency or fixture result is missing, keep that lane blocked and continue unrelated qualified tasks. Do not interpret a waiver or approved human decision as proof that a service, route, account or device actually works.

[`reference/dispatch-prerequisites.json`](../reference/dispatch-prerequisites.json) supplies explicit receipt requirements for all named variants in journeys 30–33 and for UI-ACCEPT-05 (actual authorized private Manager route and selected registered native app fixtures) and UI-ACCEPT-18 (qualified install lane, private route, distinct team roles and physical phone). These are *fixture* requirements, not blanket dependencies on every product test. A separately qualified fixture or applicable upstream result can supply a receipt if its exact scope matches and its evidence is reviewed. An install capability preflight may qualify equivalent build/host readiness for a planned fresh fixture; do not substitute an already-installed console for the clean-machine action. For UI-ACCEPT-05 remote desktop and physical phone are separate lanes; don't block a remote desktop observation on an unrelated optional phone/app. For the combined UI-ACCEPT-18 case, an actual physical phone is required; if unavailable, retain any local sub-observations without passing the combined result.

The engine-specific suite cases in journey 31 require receipts for the matching engine and the appropriate stopped restore target. Journey 35 records local and hosted goal-work variants independently and requires approval for the selected destination and budget. A local receipt cannot establish readiness for the hosted lane.

Journey 37 requires the selected chat entry point, actual connector settings, and exact engine or served model where applicable. A synthetic transport receipt can establish private routing or callback behavior. A separate authorized model receipt establishes inference. Suite work and detached recovery require the selected engine's build identity and volume-specific evidence. [Scoped chat and Harness cases](../journeys/37-scoped-chat-and-harness-work.md)

Use the metadata-only reference check.

```bash
python3 scripts/build_test_manifest.py > /tmp/test-manifest.json
python3 scripts/check_dispatch_readiness.py /tmp/test-manifest.json /path/to/reviewed-case-request.json
python3 scripts/test_dispatch_readiness.py
```

The request is a JSON record containing `test_id`, a `scope` object and `receipts`. The scope is exactly the run/fixture ID, published/source baseline, relevant product build identities, selected route lane (`local`, `private-ssh`, `private-https`, or another applicable documented lane), role identities, and device label (`desktop`, `emulated-phone`, `physical-phone`, etc.). Include every required product build: Manager and the selected native product(s) for case 05; Manager, Messaging, Workboard and the actual selected agent runtime for case 18 (key `agent-runtime`). Each required receipt must have exactly one current matching record; conflicting duplicates block until reconciled. Every receipt repeats the same scoped fields, references actual reviewed evidence, records `reviewed_by`, and its `kind`, `name`, `status`. Kinds are `preflight` (name is case ID, status pass), `human-gate` (case ID, status approved), `ordering-result` (dependency ID, status pass or explicit reviewed waiver) and `fixture` (named receipt, status pass; **no waiver**). The checker compares these declarations only; it does not inspect real devices, authenticate evidence, grant permission, execute tests, dispatch workers, or claim successful runtime integration. Coordinator/reviewer must check actual evidence, not fabricate JSON or infer authorization. Example schema below uses synthetic labels only, not an authorization or observed test result.

```json
{
  "test_id": "UI-ACCEPT-05",
  "scope": {
    "run_id": "fixture-run", "fixture_id": "planned-fixture", "baseline": "source-exact",
    "builds": {"manager": "commit-or-digest", "messaging": "commit-or-digest"},
    "lane": "private-ssh", "roles": {"owner": "fixture-owner"}, "device": "desktop"
  },
  "receipts": []
}
```

The example is deliberately blocked, not a valid ready run. Synthetic regressions verify approved-but-missing route, exact matching route, unrelated blocked product, wrong build/lane/role/fixture, missing evidence, physical-vs-emulated device and independent team roles. No runtime or network actions occur in those tests.

## Pass/fail model

- Pass: every pass criterion evidenced; no fail criterion observed.
- Fail: any fail criterion observed, or required pass criterion contradicted.
- Blocked: prerequisite/human gate missing; not counted as pass or product fail.
- A reviewed ordering waiver can allow a dependent task to start. The actual failed, blocked or pending result remains visible in its own record.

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
- Run records preserve criteria-level pass/fail/blocked and evidence links.

## Fail criteria

- Tests only exist as prose sections with no executable metadata.
- Harness must guess order, dependencies, evidence, or pass/fail from narrative.
- Recorded observations overwrite the source plan.
