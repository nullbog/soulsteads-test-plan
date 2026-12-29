---
type: "Soulsteads Test Case"
title: "ADMIN-04: Audit export"
description: "Executable Soulsteads test case ADMIN-04."
tags: ["soulsteads", "test-case", "16-admin-lifecycle", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ADMIN-04"
x-soulsteads-source: "journeys/16-admin-lifecycle.md"
x-soulsteads-phase: "16-admin-lifecycle"
x-soulsteads-order: 82
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["ADMIN-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Manager", "Gateway", "Forge", "Workboard"]
x-soulsteads-role: "Authorized audit exporter and reviewer"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ADMIN-04: Audit export

Source: [journeys/16-admin-lifecycle.md](../journeys/16-admin-lifecycle.md)

Depends on: [ADMIN-03](ADMIN-03.md)

**User job:** Answer who approved what

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Gateway, Forge, Workboard

**Role:** Authorized audit exporter and reviewer

**Severity:** P1

### Preconditions / fixtures

- Actual harmless fixture workflow with known owner, approver/reviewer, decision and timestamp; supported export surface; no real external publish.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Create one benign local job and record actual review/decision and result through ordinary UI.
2. Locate audit/history and any supported export; record available format and scope.
3. Export into private test evidence location only if supported and compare visible actor, object ID, time, decision and result.
4. Review output for private fields and retain sanitized copy; compare against native record and note unsupported fields.
5. Reopen completed job and verify exported evidence can identify it without relying on secret values or unexplained references.

### Expected results

1. The local job has a stable ID and the recorded actor, decision, time and final result.
2. The history shows the selected action. The operator can tell which fields, roles and time span the export covers or see that export is unsupported.
3. The private export can be read in its advertised format and its entries agree with the selected decision.
4. The sanitized copy preserves the record identity and outcome without secrets. Any missing fields have an explicit explanation.
5. A reviewer can use the exported identifier to locate the same final job and match its decision without separate private context.

### Negative / recovery cases

- Export a time range with no events, then include one known fixture action. Only the second report contains the matching redacted event and timestamp.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Audit/history attributes exact identity, action, outcome and time
- Supported export is readable and corresponds to actual record
- Redacted copy retains useful references without secrets

### Fail criteria

- Result or actor ambiguous, export mismatch or missing advertised export
- Sensitive material retained in shared evidence
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Job/decision ID, history screenshot, local sanitized export and field comparison; no external sending.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
