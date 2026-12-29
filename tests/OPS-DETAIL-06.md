---
type: "Soulsteads Test Case"
title: "OPS-DETAIL-06: Data retention and deletion"
description: "Executable Soulsteads test case OPS-DETAIL-06."
tags: ["soulsteads", "test-case", "26-upgrade-backup-observability", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "OPS-DETAIL-06"
x-soulsteads-source: "journeys/26-upgrade-backup-observability.md"
x-soulsteads-phase: "26-upgrade-backup-observability"
x-soulsteads-order: 169
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["OPS-DETAIL-05"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard", "Messaging", "Forge", "Gateway", "Skillstore", "Agent Home"]
x-soulsteads-role: "Data owner reviewing a scoped export and disposable deletion"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# OPS-DETAIL-06: Data retention and deletion

Source: [journeys/26-upgrade-backup-observability.md](../journeys/26-upgrade-backup-observability.md)

Depends on: [OPS-DETAIL-05](OPS-DETAIL-05.md)

**User job:** Control team data

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Workboard, Messaging, Forge, Gateway, Skillstore, Agent Home

**Role:** Data owner reviewing a scoped export and disposable deletion

**Severity:** P0

### Preconditions / fixtures

- Dedicated disposable account/project/skill/run with clearly named fixture records; documented export/retention/deletion policies, separately tested supported products; explicit owner deletion consent.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record fixture records, owning identities, references and advertised retention/export/delete capabilities.
2. Export supported records privately, validate scope and readability; preserve separate control record.
3. Review exact deletion/offboarding target and documented consequences, backup limits and retained historical audit before approval.
4. After specific owner consent, use documented operation only on selected disposable record, verify visible outcome and normal access/list view.
5. Check ordinary historical reference behavior, retained audit and unaffected control; record unsupported deletion or retention periods rather than assuming global erasure.

### Expected results

1. The initial inventory identifies the exact fixture objects, their owners and references, with supported retention, export and deletion capabilities recorded.
2. The private export opens and contains the selected scope and content, and the control record is identifiable independently.
3. The review specifies the exact target, ordinary access effect, backup limitations and historical audit retention before the decision.
4. With defined consent, the supported action records the outcome for the selected fixture. Its normal access or list view follows the declared retention behavior.
5. Historical references show the documented retained or missing state, audit reflects the actual operation, and the unrelated control is intact.

### Negative / recovery cases

- Cancel the deletion preview for the selected fixture and reopen its ordinary view. The record and historical references remain accessible, and a separate approved deletion later affects only its named target.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Deletion scope/confirmation and retention policy clear before operation
- Selected fixture state and ordinary access follow documented behavior, including explicit historical retention
- Control and unrelated data preserved; export evidence sanitized

### Fail criteria

- Wrong record or wider removal than approved
- Ghost ordinary access or unsupported complete erasure claim; misleading audit/export status
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Before/after record IDs, approved scope and receipt, sanitized export, retained-history expectations and control record.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
