---
type: "Soulsteads Test Case"
title: "SEC-01: Secret handling"
description: "Executable Soulsteads test case SEC-01."
tags: ["soulsteads", "test-case", "security", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SEC-01"
x-soulsteads-source: "journeys/10-recovery-privacy-and-release-truth.md"
x-soulsteads-phase: "security"
x-soulsteads-order: 43
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MOB-01"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["All credential-bearing products"]
x-soulsteads-role: "Owner and redacted evidence reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SEC-01: Secret handling

Source: [journeys/10-recovery-privacy-and-release-truth.md](../journeys/10-recovery-privacy-and-release-truth.md)

Depends on: [MOB-01](MOB-01.md)

**User job:** Handle secrets without leaking them.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** All credential-bearing products

**Role:** Owner and redacted evidence reviewer

**Severity:** P0

### Preconditions / fixtures

- Isolated, owner-approved test instances; temporary nonproduction credential labels, test-only Vault, harmless Gateway decision, and private Computer viewer where supported. Capture blank fields only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record each exact build and documented credential types (owner, worker, app login and viewer) before setup.
2. Use ordinary setup screens to establish the temporary owner and worker roles; verify each warning describes its actual authority and whether the value is shown once.
3. Open the documented Vault and benign Gateway decision UI, inspect role labels and masked fields without recording credentials.
4. Open the approved private fixture viewer and verify that visible URL and ordinary status information contain no secret material.
5. After sign-out, inspect sanitized support evidence and record whether credential fields remain masked or appropriately absent.

### Expected results

1. The test inventory maps each credential category to its product, issuing role, lifetime and permitted surface, without storing values.
2. The two accounts have distinct roles. Setup describes each grant and makes one-time display and recovery behavior clear.
3. The operator can identify the intended actor and pending operation without revealing stored keys, passwords or provider values.
4. The approved viewer opens on the expected workspace. Its visible address, title and status omit the credential.
5. After sign-out the private fields are unavailable. The reviewed support artifact has only non-sensitive identifiers and masked or absent values.

### Negative / recovery cases

- Cancel entry of a synthetic secret. Reopening the editor and the exported diagnostics must show no trace of its value or claim a successful connection.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Owner/setup and worker credential purpose and authority distinguishable
- Ordinary URLs, screenshots and support artifacts contain no secret values
- Expected owner-only screens maintain role boundaries and explain credential recovery limitations

### Fail criteria

- Secret present in shared evidence, visible URL or ordinary diagnostic output
- Credential purpose misleading or unauthorized viewer/login treated as available
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Role and credential-type table, blank/masked UI captures, redacted diagnostics and viewer status; never include credential values.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
