---
type: "Soulsteads Test Case"
title: "DOC-DETAIL-04: Migration guides"
description: "Executable Soulsteads test case DOC-DETAIL-04."
tags: ["soulsteads", "test-case", "28-docs-examples-and-support", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "DOC-DETAIL-04"
x-soulsteads-source: "journeys/28-docs-examples-and-support.md"
x-soulsteads-phase: "28-docs-examples-and-support"
x-soulsteads-order: 181
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["DOC-DETAIL-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Product under migration", "release documentation"]
x-soulsteads-role: "Operator with backup and destination fixture"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# DOC-DETAIL-04: Migration guides

Source: [journeys/28-docs-examples-and-support.md](../journeys/28-docs-examples-and-support.md)

Depends on: [DOC-DETAIL-03](DOC-DETAIL-03.md)

**User job:** Move from Hermes/OpenClaw/manual

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Product under migration, release documentation

**Role:** Operator with backup and destination fixture

**Severity:** P0

### Preconditions / fixtures

- Isolated copy of synthetic Hermes/OpenClaw/manual home with harmless configuration and skill examples, exact supported Home/Harness/Manager builds; no live credentials/history.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Read current migration guide and list exactly claimed imported items, supported versions and exclusions before touching fixture.
2. Create synthetic source snapshot and target workspace; record source/target identities and checks of harmless input files.
3. Follow documented import or manual preparation path for claimed fields/skills, preview changes and retain source copy.
4. Inspect resulting target artifact/configuration and compare supported fields and excluded items; confirm no assertion of live memory/history or credential import unless explicitly documented and tested.
5. Run one harmless actual first-use task on target with local fixture backend, read result and verify source remains unchanged; document unsuccessful or manual-only paths.

### Expected results

1. A checklist identifies supported source and target versions, imported data types, manual steps and explicit exclusions.
2. The source snapshot has recorded identifiers and content markers distinct from the clean target.
3. The preview names only the intended changes and the documented operation leaves the original copy available.
4. Supported fields and skill versions match the source. Excluded history, private memory and credentials are absent unless independently covered by an explicit migration contract.
5. The target produces the expected harmless output, source markers remain unchanged and any incomplete or manual step has a separate result.

### Negative / recovery cases

- Pause before cutover to inspect an incompatible fixture. The documented recovery step leaves the prior installation launchable and its stored artifact intact.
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
