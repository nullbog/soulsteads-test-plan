---
type: "Soulsteads Test Case"
title: "MGR-SETUP-11: Attention and operate"
description: "Executable Soulsteads test case MGR-SETUP-11."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-11"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 123
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-10"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager", "Workboard", "Gateway", "Forge"]
x-soulsteads-role: "Operator of synthetic attention items"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-11: Attention and operate

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-10](MGR-SETUP-10.md)

**User job:** Operate after setup

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager, Workboard, Gateway, Forge

**Role:** Operator of synthetic attention items

**Severity:** P0

### Preconditions / fixtures

- Benign fixture pending review, harmless failed workflow and known stale reporting host; supported Manager aggregation/documented native routes.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Produce each synthetic fixture state and record owning product/object ID
2. Open Manager Overview/Attention where supported; identify which states are really aggregated versus native links
3. Follow selected item to exact target, reason and owner; perform only approved fixture resolution
4. Refresh Manager and owning native view, compare status/timestamps and leave one unresolved control item
5. Repeat from authorized compact/phone view and record navigation/decision friction


### Expected results

1. Each synthetic state has an owning product and object ID.
2. Overview identifies actual aggregates separately from native links and handoffs.
3. The selected target, reason and owner match the native object and approved resolution.
4. Source and Manager status/timestamps agree after refresh while the control item remains unresolved.
5. The compact or phone path reaches the same decision and its friction is recorded.

### Negative / recovery cases

- Leave one fixture item unresolved after resolving another; its native status and any supported Manager link remain identifiable.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Attention names exact item, owner and next action, scope truthful
- Resolved state updates after native confirmation, unresolved item remains visible where supported
- Mobile primary decision reachable without hidden handoff

### Fail criteria

- Stale/hidden item, wrong destination, unsupported aggregate claimed or dismiss treated resolved
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Source item IDs, Manager before/after and control item, mobile/desktop evidence.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
