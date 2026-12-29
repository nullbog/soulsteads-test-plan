---
type: "Soulsteads Test Case"
title: "HARN-ACP-REMOVE-01: Recover an ACP session after an authorized idle removal"
description: "Executable Soulsteads test case HARN-ACP-REMOVE-01."
tags: ["soulsteads", "test-case", "38-harness-route-and-recoverable-controls", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-ACP-REMOVE-01"
x-soulsteads-source: "journeys/38-harness-route-and-recoverable-controls.md"
x-soulsteads-phase: "38-harness-route-and-recoverable-controls"
x-soulsteads-order: 305
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness", "ACP"]
x-soulsteads-role: "Harness operator and independent evidence reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["initialized-acp-peer", "isolated-owned-and-foreign-projects", "busy-and-unresolved-review-fixtures", "before-after-archive-evidence"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness", "acp-client"]}
x-soulsteads-variants: ["synthetic"]
---

# HARN-ACP-REMOVE-01: Recover an ACP session after an authorized idle removal

Source: [journeys/38-harness-route-and-recoverable-controls.md](../journeys/38-harness-route-and-recoverable-controls.md)

**User job:** Remove an idle session from the editor list and restore the original reviewed session when needed.

**Products:** Harness, ACP

**Role:** Harness operator and independent evidence reviewer.

**Human gate:** false

**Automation class:** cli

**Severity:** P0

**Variants:** synthetic

### Preconditions / fixtures

- An initialized synthetic ACP client, two owned sessions, a foreign session, an active prompt, an unresolved review and before/after byte hashes.

### Steps

1. Start a disposable ACP peer and inspect initialization capabilities. Create two sessions with distinct associated project directories and leave the target idle. Send the advertised session deletion request.
2. Try the archived session through normal ACP and CLI selection. Restore it with the supported CLI session command and then load it again.
3. Retry with a foreign ID, wrong project scope, held turn and unresolved review. Inspect session bytes and counts afterwards.
4. Start another ACP peer with a configured goal session. Inspect its advertised capability and issue `session/delete` for the fixture ID.

### Expected results

1. The peer advertises deletion and archives only the owned idle target. Ordinary listing omits it. The sibling stays available and the archived reviewed journal bytes are preserved.
2. The archived ID stays unavailable to ordinary load until explicit restore. Restoring makes the same ID and reviewed transcript available. Archive and restore dispatch no inference.
3. Foreign or unavailable scopes and busy/unresolved work are refused. Existing state, active review and other journals are preserved.
4. Goal-configured sessions do not advertise removal. The request is unavailable and leaves the original session state intact.

### Negative / recovery cases

- Exercise repeated removal and process restart. Use the read-only archive state to distinguish an already removed target from a failed request.

### Pass criteria

- The advertised action archives the exact idle session and preserves bytes. Explicit restore recovers the same session, and the independent unsafe scopes are refused.

### Fail criteria

- Deletion erases history, targets another session, cancels active work, affects an unresolved review or starts inference.

### Blocked criteria

- The exact build, selected approved fixture, originating scope or required independent evidence is unavailable.

### Evidence

- Capability and method results, scoped identifiers, before/after journal hashes, active review, archive/restore readback and model counts.

### Cleanup

- Settle disposable work through its own controls, stop the fixture process and keep sanitized evidence before removing temporary state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
