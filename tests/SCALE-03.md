---
type: "Soulsteads Test Case"
title: "SCALE-03: Concurrent editors/agents"
description: "Executable Soulsteads test case SCALE-03."
tags: ["soulsteads", "test-case", "15-scale-and-concurrency", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SCALE-03"
x-soulsteads-source: "journeys/15-scale-and-concurrency.md"
x-soulsteads-phase: "15-scale-and-concurrency"
x-soulsteads-order: 78
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["SCALE-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Manager", "Messaging"]
x-soulsteads-role: "Two independent editors of the same fixture"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SCALE-03: Concurrent editors/agents

Source: [journeys/15-scale-and-concurrency.md](../journeys/15-scale-and-concurrency.md)

Depends on: [SCALE-02](SCALE-02.md)

**User job:** Avoid lost updates

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard, Manager, Messaging

**Role:** Two independent editors of the same fixture

**Severity:** P0

### Preconditions / fixtures

- Disposable editable issue/policy/skill where versioned edits or multi-editor behavior actually supported; two explicitly authorized test editors.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record common initial fixture revision and exact editable fields; open it under both test identities.
2. Have first editor make a harmless labelled change and verify saved record and resulting revision.
3. Have second editor use ordinary save workflow from their previously opened form with a separate harmless value.
4. Inspect whether conflict, refresh requirement or merge behavior is clearly communicated; follow supported correction.
5. Reopen object and independently compare final values and history against intended agreed changes.

### Expected results

1. Both editors see the same object and revision, with the expected permissions on the chosen fields.
2. The first value persists with a new revision, actor and time.
3. The second save preserves the first change or explicitly identifies a conflict before accepting a replacement.
4. The second editor can inspect the newer state and choose a supported correction. A merge shows which values will be retained.
5. The final record matches the agreed field values and history attributes both edits or the rejected attempt correctly.

### Negative / recovery cases

- Save two edits from the same baseline. The later editor sees the updated revision or a conflict, and an unrelated field from the first edit survives.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Concurrent editing behavior is explicit and attributable
- Conflict correction or documented merge preserves agreed values without silently discarding prior work
- Final revision, identity and audit state agree

### Fail criteria

- Silent overwrite or unexpected loss of another edit
- Wrong account attribution, misleading save confirmation or stuck conflict with no guidance
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Initial/final revision IDs, two labelled proposed edits, UI conflict/merge/recovery and final record.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
