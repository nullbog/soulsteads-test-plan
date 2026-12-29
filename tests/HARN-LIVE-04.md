---
type: "Soulsteads Test Case"
title: "HARN-LIVE-04: Reconcile local statistics against tool-using sessions"
description: "Executable Soulsteads test case HARN-LIVE-04."
tags: ["soulsteads", "test-case", "33-harness-workflows", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-LIVE-04"
x-soulsteads-source: "journeys/33-harness-workflows.md"
x-soulsteads-phase: "33-harness-workflows"
x-soulsteads-order: 276
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture operator and independent evidence reviewer."
x-soulsteads-severity: "P2"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["approved-local-model", "retained-usage-journals"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "model-runtime"], "variant_model": {"qwen4": "qwen4", "qwen38": "qwen38", "halogen-qwen3-8-flash-next": "halogen-qwen3.8-flash-next"}}
x-soulsteads-variants: ["qwen4", "qwen38", "halogen-qwen3-8-flash-next"]
---

# HARN-LIVE-04: Reconcile local statistics against tool-using sessions

Source: [journeys/33-harness-workflows.md](../journeys/33-harness-workflows.md)

**User job:** Inspect aggregate model usage and tool outcomes without sharing private conversation data.

**Products:** Harness

**Role:** Fixture operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P2

**Variants:** qwen4, qwen38, halogen-qwen3-8-flash-next

### Preconditions / fixtures

- Provide the two recent local journals from equivalent live Plan/Build and reviewed-edit runs for the selected model. Record the profile and state that own each, and keep the sessions idle.
- The read and write or edit attempts must be observable in the respective journals. Preserve the underlying records so an independent reviewer can derive the expected figures.

### Steps

1. Count each source journal's `model_usage` and `tool_attempt` records and sum the reported prompt and completion token fields independently. Record the number of responses missing either usage field and each original journal digest.
2. For each profile and state pair run `"$HARNESS" --config "$PROFILE" --home "$STATE" stats --days 7 --models --tools --json`. Check the default project scope and identify each tool row.
3. Compare the returned response counts, usage totals, missing-usage counts, and tools to the independent calculations.
4. Check that the output contains no fixture prompt marker, argument, workspace path, or session ID. Compare each journal digest with its original value.

### Expected results

1. The independent count identifies the two real tool attempts in each journal, all recorded usage, and the baseline bytes.
2. The JSON report identifies the scoped project totals. Rows show `read_file` and `write_file` for the Plan/Build journal and `read_file` and `edit_files` for the edit journal.
3. The response counts, token sums and missing-field counts match the source records. The tool rows account for exactly the recorded attempts.
4. The report omits the private fixture contents and paths, and both source journals retain their original byte digests.

### Negative / recovery cases

- Use the deterministic stats CLI fixture to compare current project versus `--all-projects`, check a fork's inherited history adds no usage, and confirm that live or incomplete journals are reported as skipped.

### Pass criteria

- Each live journal's visible statistics match the recorded evidence exactly, with skipped coverage and missing token fields represented explicitly.

### Fail criteria

- The report repeats inherited usage, treats missing usage as covered, gives mismatched counts, exposes private journal details, or changes journal bytes.

### Blocked criteria

- Recent closed journals from the actual selected model, their owning profiles, or the records needed for independent readback are unavailable.

### Evidence

- Record the report JSON, independent arithmetic and byte comparisons. Keep full journals private and record only redacted references.

### Cleanup

- Keep the source journals until review is complete, then remove only the disposable test state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
