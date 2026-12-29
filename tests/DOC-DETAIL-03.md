---
type: "Soulsteads Test Case"
title: "DOC-DETAIL-03: Support diagnostic handoff"
description: "Executable Soulsteads test case DOC-DETAIL-03."
tags: ["soulsteads", "test-case", "28-docs-examples-and-support", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "DOC-DETAIL-03"
x-soulsteads-source: "journeys/28-docs-examples-and-support.md"
x-soulsteads-phase: "28-docs-examples-and-support"
x-soulsteads-order: 180
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["DOC-DETAIL-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["All products with support diagnostics"]
x-soulsteads-role: "Fixture owner and separate support reader"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# DOC-DETAIL-03: Support diagnostic handoff

Source: [journeys/28-docs-examples-and-support.md](../journeys/28-docs-examples-and-support.md)

Depends on: [DOC-DETAIL-02](DOC-DETAIL-02.md)

**User job:** Get help safely

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** All products with support diagnostics

**Role:** Fixture owner and separate support reader

**Severity:** P0

### Preconditions / fixtures

- Known benign local failure, documented support/diagnostics commands or UI, disposable fake account and fixture correlation ID; local issue-template draft only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Reproduce ordinary fixture failure and record expected versus observed result and exact build/platform.
2. Generate diagnostic bundle using documented supported route; inspect included filenames/categories locally.
3. Review bundle for private material and redact or omit unnecessary fields; ensure fake credential marker is absent before sharing.
4. Complete local support issue template with minimal permitted diagnostic excerpt, reproduction steps, timestamps and build identifier.
5. Have independent fixture reviewer confirm evidence explains known cause or narrows next action, and that all attachment references are safe. Do not actually submit externally.

### Expected results

1. The report contrasts the intended outcome with the actual failure and includes a repeatable fixture and exact platform and build.
2. The generated bundle opens locally and its inventory matches the documented categories.
3. The sanitized copy omits private material and the synthetic credential marker. Original sensitive files stay out of attachments.
4. A local draft records the minimum reproducible steps, timestamp, build and relevant diagnostic lines, without unrelated data.
5. The reviewer can explain the failure or identify a specific next check from the sanitized draft. No external submission occurs.

### Negative / recovery cases

- Exclude a sensitive attachment from the handoff. The support reader can still identify the relevant build and failure from the redacted evidence.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Support packet contains actionable reproduction, version, expected/actual and relevant diagnostics.
- Sensitive and unrelated content is absent from proposed share; original local raw data remains private.
- Local draft can be understood by a new reviewer without additional secret-bearing context.

### Fail criteria

- Secret or private project data appears in shareable bundle.
- Missing build/reproduction/diagnostic correlation leaves support unable to interpret failure.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Redacted diagnostic manifest, local template draft, fixture error ID and review checklist; no external publication.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
