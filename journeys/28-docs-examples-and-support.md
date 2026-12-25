---
type: "Test Journey"
title: "Docs examples and support"
description: "Soulsteads test plan concept: Docs examples and support."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:10:00Z"
x-soulsteads-path: "journeys/28-docs-examples-and-support.md"
---

# Docs examples and support

## DOC-DETAIL-01: Executable docs examples

**User job:** Copy commands that work

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Exact public README/quickstart and corresponding release artifact or separately labeled source checkout; fresh supported disposable machine for each chosen product.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Locate canonical install path from README, capture exact URL/document revision and prerequisites, distinguishing CLI/service/source outcome.
2. Copy documented command verbatim into isolated approved fixture after inspecting source; record actual exit and observable successful receipt/installed artifact.
3. Complete one real harmless first-use operation with documented next steps and check expected output or UI; do not substitute the demo when normal install claimed.
4. Follow linked help/troubleshooting for missing prerequisite on separate fixture or documented unsupported lane; record actionable outcome.
5. Repeat separately for advertised release and source where applicable, compare command behavior and labels, and file precise stale-doc observations.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Exact documented supported command works and verified artifact/first operation match claims.
- Links and prerequisites are accurate; release/source outcomes clearly labeled.
- Blocked platform or failed transfer is explicit and not reported successful.

### Fail criteria

- Command stale, wrong artifact/path or expected output unavailable despite supported fixture.
- Source-only feature or a binary receipt falsely proves released first-use workflow.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Document/commit URLs, exact commands, platform, asset digest and receipt, actual first-use output/error and screenshots.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## DOC-DETAIL-02: Error message quality

**User job:** Recover from failures

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Disposable supported builds and normal invalid field/missing prerequisite/unavailable local service fixtures; no real password or provider account required.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Choose ordinary documented recoverable user error and record exact app, role and input category without secrets.
2. Observe actual user-facing message and record cause category, affected object and next action.
3. Follow documented safe remediation on fixture, preserving prior state and security settings.
4. Retry normal harmless operation and verify actual expected outcome; distinguish successful fix from transient message disappearance.
5. Compare error/recovery across chosen UI and supported CLI path and cite exact builds, recording any message that remains unclear.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Message names affected object/cause and a practical documented next step.
- Remediation returns genuine expected result without unexpected state loss.
- Errors preserve safe detail, no raw secret or misleading recovery.

### Fail criteria

- Opaque stack/code with no understandable guidance, or generic error contradicting fixture.
- Recovery does not fix operation, destroys unrelated state or advises weakening protection.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact redacted error text/screens, fixture reason, documented recovery reference, before/after observed result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## DOC-DETAIL-03: Support diagnostic handoff

**User job:** Get help safely

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Known benign local failure, documented support/diagnostics commands or UI, disposable fake account and fixture correlation ID; local issue-template draft only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Reproduce ordinary fixture failure and record expected versus observed result and exact build/platform.
2. Generate diagnostic bundle using documented supported route; inspect included filenames/categories locally.
3. Review bundle for private material and redact or omit unnecessary fields; ensure fake credential marker is absent before sharing.
4. Complete local support issue template with minimal permitted diagnostic excerpt, reproduction steps, timestamps and build identifier.
5. Have independent fixture reviewer confirm evidence explains known cause or narrows next action, and that all attachment references are safe. Do not actually submit externally.

### Negative / recovery cases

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

## DOC-DETAIL-04: Migration guides

**User job:** Move from Hermes/OpenClaw/manual

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Isolated copy of synthetic Hermes/OpenClaw/manual home with harmless configuration and skill examples, exact supported Home/Harness/Manager builds; no live credentials/history.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Read current migration guide and list exactly claimed imported items, supported versions and exclusions before touching fixture.
2. Create synthetic source snapshot and target workspace; record source/target identities and checks of harmless input files.
3. Follow documented import or manual preparation path for claimed fields/skills, preview changes and retain source copy.
4. Inspect resulting target artifact/configuration and compare supported fields and excluded items; confirm no assertion of live memory/history or credential import unless explicitly documented and tested.
5. Run one harmless actual first-use task on target with local fixture backend, read result and verify source remains unchanged; document unsuccessful or manual-only paths.

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Migration scope and limits are upfront, supported content matches synthetic source.
- Source snapshot preserved, target identity clear, excluded data not falsely imported.
- New environment performs verified benign task via supported route.

### Fail criteria

- False compatibility or automatic credential/history claim, source unexpectedly modified or content lost.
- Imported artifact is claimed functional without actual first-use verification.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Guide/revisions, source/target fixture manifests/digests, import preview/receipt, supported/excluded field table and actual task result.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
