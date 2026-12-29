---
type: "Soulsteads Test Case"
title: "HARN-WORK-01: Inspect exact-project Harness work without starting an engine"
description: "Executable Soulsteads test case HARN-WORK-01."
tags: ["soulsteads", "test-case", "37-scoped-chat-and-harness-work", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-WORK-01"
x-soulsteads-source: "journeys/37-scoped-chat-and-harness-work.md"
x-soulsteads-phase: "37-scoped-chat-and-harness-work"
x-soulsteads-order: 295
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Local Harness operator and independent journal reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["isolated-harness-home", "exact-project-journals", "held-waits-and-stale-receipts", "offline-request-and-state-counter"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness"]}
x-soulsteads-variants: ["local"]
---

# HARN-WORK-01: Inspect exact-project Harness work without starting an engine

Source: [journeys/37-scoped-chat-and-harness-work.md](../journeys/37-scoped-chat-and-harness-work.md)

**User job:** Find current, waiting or interrupted work and the supported inspection command.

**Products:** Harness

**Role:** Local Harness operator and independent journal reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P1

**Variants:** local

### Preconditions / fixtures

- Seed one Harness agent and private home with two distinct recorded projects, including a nested project. Prepare active detached runs, held approval and question attempts, a waiting goal, an interrupted run, stale or dead receipts, a torn journal tail, and an already completed run.
- Use synthetic fixture content and an independently counted provider. Hold active work at repeatable boundaries and freeze bytes or use a quiet boundary for comparisons. Keep one credentialless profile and one empty home.

### Steps

1. Run `soulsteads-harness work` and `soulsteads-harness work --json` with the intended profile and home. Compare all rows with the exact-project journals and worker leases.
2. Inspect genuine waiting input and approval through each row’s `next_action`. Inspect a stopped or stale receipt and the waiting goal with the suggested read-only command. Compare with the underlying receipts and journal evidence.
3. Run `work --workspace PATH --limit 1 --json` for the nested project, and then run without the override. Test invalid limits and inspect a bounded scan or unavailable journal record.
4. Repeat while a stopped worker’s journal is independently available and after a newer run supersedes an older receipt. Observe the torn-tail bytes and the effect of a live writer on certainty.
5. Point the credentialless profile at the populated fixture, then inspect the missing home. Compare provider count, file hashes and directory creation before and after each inspection.

### Expected results

1. The default report is scoped to the selected agent, home and exact project. JSON is versioned and includes fixed status, evidence, identifiers and next action. It omits private labels, prompts, paths, contents and credentials and excludes completed and unrelated work.
2. Verified live waits have matching journal and worker evidence. Read-only actions identify the intended session, pending review or question without deciding it. Stopped and stale receipts are distinguished from journal-only evidence and supply inspection instead of resumption.
3. Only the exact selected project is visible. Output respects the accepted row bound and reports `limited: true` for incomplete coverage. Invalid bounds are refused without work.
4. An unrelated lease or stale receipt cannot claim a live prompt. A newer run owns the current association. An incomplete journal is surfaced for inspection and its existing bytes stay intact.
5. Reports require no provider calls or credentials. Inspection does not write to recorded state, trigger resume or create the missing home.

### Negative / recovery cases

- Include a same-agent foreign project and a copied or mismatched task receipt. Use a fixture marker in private input, review and raw journal text and verify it is absent from both report formats.

### Pass criteria

- Exact scope, redaction, evidence categories, bounded coverage and read-only suggestions agree with independent fixture observations.

### Fail criteria

- A foreign or terminal task leaks into the report, private details appear, stale state is reported as live without evidence, or inspection dispatches or writes work.

### Blocked criteria

- The project identities, held controls, journal fixture or provider/side-effect counter are unavailable.

### Evidence

- Harness revision, scope and ID digests, both report forms with fixture details redacted, observation statuses, provider count and before/after bytes.

### Cleanup

- Release held requests through their own authorized controls, stop the fixture peer and remove disposable homes.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
