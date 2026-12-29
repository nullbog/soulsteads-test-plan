---
type: "Soulsteads Test Case"
title: "HARN-BG-03: Bound summary budgets and provider limits"
description: "Executable Soulsteads test case HARN-BG-03."
tags: ["soulsteads", "test-case", "35-harness-background", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-BG-03"
x-soulsteads-source: "journeys/35-harness-background.md"
x-soulsteads-phase: "35-harness-background"
x-soulsteads-order: 284
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture operator and independent reviewer."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "provider"], "required_receipts": ["approved-model-destination", "bounded-provider-fixture", "eligible-history", "checkpoint-and-usage"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "model-runtime"], "variant_is_lane": true}
x-soulsteads-variants: ["local", "provider"]
---

# HARN-BG-03: Bound summary budgets and provider limits

Source: [journeys/35-harness-background.md](../journeys/35-harness-background.md)

**User job:** Preserve a usable session when long-running work reaches checkpoint, provider, time or token limits.

**Products:** Harness

**Role:** Fixture operator and independent reviewer.

**Human gate:** true (approve the exact model destination, test data and cost ceiling).

**Automation class:** cli

**Severity:** P1

**Variants:** local, provider

### Preconditions / fixtures

- Use isolated long synthetic histories and an approved model with explicit context, auto-compaction, deadline, provider timeout and session token limits. Prepare an independent controlled provider for output-cap, missing-usage, failure and timeout lanes; never represent those synthetic responses as the real model.
- Record the summary budget default and a separate opt-in larger allowance, provider maximum, selected adapter and checkpoint identities. Do not share the test home with an older client when using version 3 reservations.

### Steps

1. Preview the profile and create a history eligible for manual and automatic compaction. Record its journal prefix and current checkpoint before invoking a bounded summary.
2. Run a tool-free compaction at the default summary budget and inspect the recorded summary request, reported usage and resulting checkpoint; reopen and continue the same session.
3. On a separate profile opt in to a larger `compaction_max_output_tokens`; test the configured provider cap lower than that allowance with the controlled peer, and continue using the resulting checkpoint.
4. Exercise refused, truncated, failed and interrupted summary responses on isolated copies, including missing reported usage and a token ceiling. Compare request counts, charges and the last usable checkpoint after reopening.
5. Exercise provider idle timeout and a full-run deadline using held controlled responses. Inspect status, journal and request counter before any operator continuation.
6. Compare the selected real model's actual long-session result and checkpoint evidence with the controlled limit observations; record distinct adapter, model and result for each lane.

### Expected results

1. Destination and limits are explicit, the original journal is preserved, and the eligible source and prior checkpoint are identifiable.
2. One bounded summary request has no tools, defaults to 1024 output tokens subject to a lower applicable provider cap, and only a useful validated summary becomes the selected checkpoint. Resume retains original history and recent anchors.
3. The configured allowance applies to manual and automatic summaries within the documented 1–8192 range; an existing lower provider cap wins. Values above 1024 use a version 3 reservation, and continuation validates the resulting checkpoint.
4. Unusable or interrupted summaries do not replace the last usable checkpoint or silently retry; reported usage is accounted for and missing usage remains unknown. Session token admission follows the configured ceiling and missing-usage policy.
5. Idle timeout and run deadline are distinct; a timed-out model POST is not automatically retried and the provider may already have accepted it. The operator inspects effects and the journal before continuing.
6. Model evidence and controlled failure results are separately attributable. A provider health check, a summary request or a fixture-only response is not proof of successful long-session work.

### Negative / recovery cases

- Reject invalid summary budgets and invalid auto-compaction thresholds without mutating history. Preserve and reopen the most recent valid checkpoint after a failed summary; do not weaken limits to claim success.

### Pass criteria

- Actual summary, continuation, bounded provider behavior, failure accounting and recovery are demonstrated with explicit controls and separate real-model evidence.

### Fail criteria

- An invalid or tool-using summary becomes a checkpoint, a provider cap is exceeded, a failed summary replaces valid state, usage is invented, or a timed-out POST is silently replayed.

### Blocked criteria

- A real model, approved hosted budget, eligible history, controlled protocol fixture or exact build with the advertised controls is unavailable.

### Evidence

- Redacted configuration, adapter and build IDs, counters, summary cap, checkpoint versions, outcome codes and fixture digests; exclude private content and credentials.

### Cleanup

- Stop the test runtime and controlled peer and delete only their isolated homes, histories and synthetic workspace after evidence is retained.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
