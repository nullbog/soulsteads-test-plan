---
type: "Soulsteads Test Case"
title: "HARN-HANDOFF-01: Transfer reviewed session text without leaking local paths"
description: "Executable Soulsteads test case HARN-HANDOFF-01."
tags: ["soulsteads", "test-case", "38-harness-route-and-recoverable-controls", "cli"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "HARN-HANDOFF-01"
x-soulsteads-source: "journeys/38-harness-route-and-recoverable-controls.md"
x-soulsteads-phase: "38-harness-route-and-recoverable-controls"
x-soulsteads-order: 308
x-soulsteads-automation-class: "cli"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Harness"]
x-soulsteads-role: "Fixture operator and independent privacy reviewer."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local"], "required_receipts": ["separate-private-homes-and-output", "controlled-loopback-model-and-counters", "synthetic-path-and-privacy-markers", "selected-workspace-path-variant"], "required_roles": ["operator", "reviewer"], "required_build_keys": ["harness"]}
x-soulsteads-variants: ["standard", "symlinked"]
---

# HARN-HANDOFF-01: Transfer reviewed session text without leaking local paths

Source: [journeys/38-harness-route-and-recoverable-controls.md](../journeys/38-harness-route-and-recoverable-controls.md)

**User job:** Transfer approved conversation text to a new local session while keeping local paths, permissions and prior tool calls private.

**Products:** Harness

**Role:** Fixture operator and independent privacy reviewer.

**Human gate:** true (inspect the exact text and receiving destination before each confirmation).

**Automation class:** cli

**Severity:** P0

**Variants:** standard, symlinked

### Preconditions / fixtures

- Use an exact Harness build, isolated source and destination homes and workspaces, private owner-only output directory, synthetic completed conversation with one harmless tool result, and a controlled loopback model with independent request and effect counters. Use synthetic markers for private paths, titles and credentials. Keep them out of the visible conversation in the successful transfer. No hosted inference is required.
- Run `standard` with ordinary physical temporary paths. Run `symlinked` independently with the temporary root reached through a symlink and, separately, an explicitly supplied `--workspace` symlink to the same physical project. Keep the supplied and resolved paths in a private record. Use the matching Harness checkout to run `cargo test --locked --test session_handoff` with `TMPDIR` set to the selected root.

### Steps

1. Create the completed source session with the controlled fixture, record its session and private journal digest, and record model and tool-effect counters. Inspect `sessions export SESSION --output FILE` without confirmation.
2. Confirm the metadata-only export using its displayed confirmation, inspect the output and permissions, and try to import that metadata-only file into the separate destination.
3. In a fresh output file, preview `sessions export SESSION --output FILE --include-chat`, inspect the exact visible text and sensitive-data warning, then confirm that particular review. Compare its payload against the private source journal and privacy markers.
4. Preview `sessions import FILE` into the destination, inspect the exact receiving agent and canonical project, and test the confirmation against a changed workspace and changed destination profile before restoring the reviewed scope.
5. Confirm the unchanged import. Inspect the new session and private journal, then attempt to use it under another workspace or source home. Compare source bytes and all request and effect counters.
6. Explicitly continue the imported session with one harmless new request. Inspect the controlled model input and counters separately from the transfer.
7. In isolated copies, change the export destination, alter the source session after review, or modify the handoff file after import review. Attempt each old confirmation. Also try symlinked, hard-linked, public-permission and malformed handoff files, a locked or unfinished source, and a torn journal.
8. Put the configured workspace path and its resolved physical path into separate source user turns and repeat metadata-only and `--include-chat` export previews. In the symlinked variant also supply the workspace alias explicitly with `--workspace` and compare its metadata review to the default project.

### Expected results

1. Metadata review is offline and creates no output file. It exposes neither conversation text nor private markers. The baseline records the original session and counters.
2. The private mode-0600 file contains only the handoff format and completed-turn count. Importing it as chat fails. No model or tool request is made.
3. The separate chat review warns about sensitive and misleading content. Its confirmed file contains only the approved completed user/assistant text and excludes private paths, instructions, titles, tool names/results, source session ID, credentials and endpoint.
4. Import review makes no new session and identifies the receiving agent and resolved project. A changed workspace or destination profile refuses the old confirmation without import or dispatch.
5. A distinct session is created in the reviewed destination with imported text recorded as untrusted and no carried tool grants, decisions or effects. Harness refuses a different workspace or home. The original journal bytes and the model and tool counters remain unchanged.
6. Only the deliberate new request contacts the fixture model. The model receives the imported text as untrusted context. No old tool call runs and the original source journal stays unchanged.
7. Each stale, unsafe or malformed case is refused without a new file, imported session, model request or tool effect. The torn source bytes remain unchanged. A fresh review is needed after a legitimate change.
8. Both lexical and resolved workspace strings are absent from metadata reviews and cause `--include-chat` export to be refused with no output file. Explicit `--workspace` alias selection keeps the same canonical project binding and cannot make the alias text exportable.

### Negative / recovery cases

- Preserve and compare private byte snapshots for each refusal. After restoring a valid source, file and destination, obtain a new review. Use only the loopback fixture and synthetic credentials.

### Pass criteria

- For the selected path variant, only the reviewed text reaches the destination. The observed counters confirm zero dispatches during transfer and no replay. Changes to the reviewed scope and attempts to export known local paths are refused.

### Fail criteria

- A path or private marker leaks, a stale review authorizes a changed scope, metadata imports as chat, an export/import dispatches a request or replays a tool, or a refusal changes source bytes.

### Blocked criteria

- The exact build, private separate homes, controlled loopback peer, path-variant fixture, reviewer or independent counters are unavailable.

### Evidence

- Build identity, variant, redacted session relationships, review/refusal outcomes, mode bits, byte digests and request/effect counts. Keep full text, paths, confirmation codes, credentials and raw journals private.

### Cleanup

- Stop only the fixture peer and remove the isolated homes, workspaces, alias and output files after recording sanitized evidence.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
