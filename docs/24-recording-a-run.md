---
type: "Test Plan Document"
title: "Record and review a test run"
description: "Prepare an exact fixture, pair actions with observations and account for every named variant."
tags: ["soulsteads", "test-plan", "evidence"]
timestamp: "2026-12-29T05:00:00Z"
x-soulsteads-path: "docs/24-recording-a-run.md"
---

# Record and review a test run

Use the [test index](../reference/test-index.md) to select the user job and variants. Open the case and read the linked journey's shared setup, including its provider or product table. Each case has a role, products, severity, prerequisites, actions, expected results, recovery, pass and failure conditions, blockers, evidence and cleanup. Use Python 3.10 or later from the plan root.

The tools work offline. They compare declarations and report gaps. A human reviewer still has to inspect the evidence, the appropriateness of the fixture and each required authorization. No command on this page starts a product, contacts a model, sends a chat message or grants a permission.

## 1. Create the run folder and select a case

Use a new private folder outside the checkout. Keep the run ID and baseline common across the records that belong together. A new baseline or retest has its own report.

```sh
umask 077
run=$(mktemp -d)
mkdir "$run/records" "$run/evidence"
python3 -B scripts/validate_test_graph.py
python3 -B scripts/build_test_manifest.py > "$run/plan.json"
python3 -B scripts/run_record.py create CHAT-SCOPE-03 --variant slack > "$run/draft.json"
```

Omit `--variant` for a case without named variants. For this example the other required variant is `discord`. Give each variant its own fixture, evidence and record. Product checks with a `PRODUCT-` prefix also have distinct IDs. One shared screenshot of a navigation menu cannot demonstrate each product action.

## 2. Identify the exact fixture

Edit the draft's `scope` using opaque, stable identifiers. The draft suggests required keys and the lane or served model when uniquely specified. Confirm these against the actual environment.

| Field | What to record |
| --- | --- |
| `run_id`, `fixture_id` | Run identifier and a separate disposable fixture ID. Include enough information in the evidence to distinguish retries. |
| `baseline`, `builds` | Release, source or website baseline and an exact identity for each relevant product. Include the image digest and engine version for a container. Use distinct build keys for the comparison build and the candidate. |
| `variant`, `lane`, `device` | Exact named variant where present, supported route or engine, and actual device. Record browser/version, viewport, OS and input method in evidence. A simulated phone provides only emulation evidence. |
| `model` and `builds.model-runtime` | For a model variant, verify the exact served ID and private deployment revision. Keep the server address private. A model's build must be consistent across its cases. |
| `roles` | Each required role mapped to a distinct fixture identity. Use labels that the reviewer can reconcile with access grants and the action log. |

For example, a local Slack event replay needs exact `messaging` and `chat-connector` builds, distinct `owner` and `operator` identities, a device and a fixture. The [fixture rules](../reference/dispatch-prerequisites.json) name the required evidence. A real-account run uses [CHAT-SCOPE-04](../tests/CHAT-SCOPE-04.md) and its own authorization. For [IMAGE-MSG-01](../tests/IMAGE-MSG-01.md) the variant prefix, engine lane and engine build key must agree. For [WEB-MODE-01](../tests/WEB-MODE-01.md) include the selected product's build. For [SUITE-RUN-05](../tests/SUITE-RUN-05.md) include the individual locked source revisions, engine, suite image and model runtime.

## 3. Record prerequisites before starting

Generate pending receipts from the completed scope. Never redirect input and output to the same path.

```sh
record="$run/records/CHAT-SCOPE-03.slack.json"
python3 -B scripts/run_record.py prepare "$run/draft.json" > "$record"
python3 -B scripts/check_dispatch_readiness.py "$run/plan.json" "$record"
```

The initial check should report missing evidence. The reviewer records a decision for each applicable receipt with `status`, `reviewed_by` and evidence links. Every receipt carries a copy of the scope. If a role, fixture, device, lane, model or build changes, prepare new evidence for that scope.

| Receipt | What must be established |
| --- | --- |
| `preflight` | Check the case's stated prerequisites, fixture isolation and controls. Record `pass` with the case ID. |
| `fixture` | Demonstrate the named condition, such as a working allowed-room fixture and independent request counter. Only an evidenced `pass` qualifies. |
| `ordering-result` | Link the applicable dependency's `pass` or a documented owner decision of `waived` for ordering only. |
| `human-gate` | Record `approved` only after the authorized person has reviewed that specific scope. Also retain any required in-product approval for the exact action when prompted. |

Run the readiness check again before assignment. A missing decision, two conflicting decisions or a stale receipt cannot authorize the run. If a prerequisite is unavailable, record the blocker, its owner and how to resume. Preserve unrelated results and continue other ready cases.

## 4. Compare what happened with what was expected

Enter the executor's fixture identity in `performed_by`. Leave the source text, step numbers, titles and execution metadata unchanged. Record the observation immediately after each action. Give every completed row a `result`, specific `actual` value and one or more redacted `evidence` links.

For a chat routing test, a useful observation might read “After replaying event 17 in room B the provider and model counters stayed at 2. Event 18 in room A advanced both to 3.” Link the two before/after counter exports and the selected fixture's sanitized event log. This is an illustration, never evidence for an actual run.

| Row | How to judge it |
| --- | --- |
| `observations` | Compare the action's exact expected result with the value, state, ID, count or visible copy seen. Include reload or restart evidence when required. |
| `checks.negative_recovery` | Exercise the specified invalid input or interruption, verify the absent effect and confirm recovery. |
| `checks.pass_criteria` | A pass requires affirmative evidence that the condition held. |
| `checks.fail_criteria` | Mark `fail` if the described hazard occurred. Mark `pass` only when the evidence demonstrates its absence. |
| `checks.cleanup` | Confirm restoration or removal of only the disposable resources owned by this run. Retain the reviewed, redacted artifacts. |

Leave unattempted rows `pending`. For a blocked row, explain what prevented the observation, attach evidence and fill the record's `blocker`. If no action could begin, fill `blocker` with the exact missing prerequisite and next action, leaving unattempted rows pending. For a failure, link the [defect](../templates/defect.md) in `defect`. An observed failure takes precedence over a later blocker. A known failure remains a failure until a separate retest succeeds.

An independent reviewer inspects the underlying evidence and enters `reviewed_by`. This identity must match the fixture's reviewer when that role is declared. Never store invitation codes, service keys, private chat bodies, actual credentials, private absolute paths or customer information in evidence.

## 5. Report the entire selected scope

```sh
python3 -B scripts/run_record.py check "$record"
python3 -B scripts/run_record.py summary --case CHAT-SCOPE-03 "$run"/records/*.json
python3 -B scripts/run_record.py summary "$run"/records/*.json > "$run/summary.json"
```

The selected summary expects Slack and Discord. Repeat `--case` to select additional IDs. Omitting the filter compares against the entire plan. The summary lists every unreported variant, status counts, priority counts and remaining prerequisites. A missing record is distinct from a pending observation and a named blocker. Use the [result summary](../templates/result-summary.md) for the review decision and its scope.

A successful `create` or `prepare` exits 0. For readiness, `check` and `summary`, exit 0 means ready or fully passed for the specified scope. Exit 1 indicates outstanding results, a failed check or missing prerequisites. Exit 2 indicates invalid input, for example changed expectations, duplicate results or inconsistent product builds. Review the reason and keep the original evidence. A successful subset does not establish a release verdict.

## Pass criteria

- Every selected case and variant has an independent, reviewed record under the intended run and build identities.
- Observed values, negative controls, recovery and cleanup reconcile with primary redacted evidence.
- The summary identifies any remaining decisions and the exact scope covered.

## Fail criteria

- A receipt from another scope, a copied expectation, a mock reply or an unreported variant is counted as an actual pass.
- A failed action is hidden by a blocker, waiver or later successful retest.
