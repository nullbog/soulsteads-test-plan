---
type: "Soulsteads Test Case"
title: "CONTRACT-01: Workboard API/MCP contract"
description: "Executable Soulsteads test case CONTRACT-01."
tags: ["soulsteads", "test-case", "25-contracts-and-protocols", "api"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "CONTRACT-01"
x-soulsteads-source: "journeys/25-contracts-and-protocols.md"
x-soulsteads-phase: "25-contracts-and-protocols"
x-soulsteads-order: 156
x-soulsteads-automation-class: "api"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["api-response", "log", "observed-result"]
x-soulsteads-products: ["Workboard"]
x-soulsteads-role: "Authorized owner, assigned worker and independent reviewer using supported API/MCP clients"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# CONTRACT-01: Workboard API/MCP contract

Source: [journeys/25-contracts-and-protocols.md](../journeys/25-contracts-and-protocols.md)

**User job:** Integrate safely

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard

**Role:** Authorized owner, assigned worker and independent reviewer using supported API/MCP clients

**Severity:** P0

### Preconditions / fixtures

- Disposable Workboard database, installed supported build, two test identities (worker and reviewer), documented API or MCP client and harmless issue/evidence fixture.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Read the build-matched API/MCP documentation and identify supported operations and identity requirements; capture advertised schema/version.
2. Create a harmless issue through the ordinary authorized client and read it back; correlate issue ID and expected fields with the actual UI.
3. Perform supported claim, evidence and review operations as the appropriate test identities; verify resulting state and audit records.
4. Submit ordinary invalid required-field input in a separate test case using documented validation behavior; confirm clear feedback and preservation of existing issue.
5. Repeat a supported read and, where documented, idempotent submission; confirm response schema and no unexpected extra issue or evidence receipt.

### Expected results

1. The captured contract matches the tested build and identifies the operation schemas, versions and roles used by the fixture.
2. The created issue has one stable ID and the read response and live detail agree on the submitted fields.
3. The claim, evidence and review states are reflected under the correct fixture roles with durable audit or reviewed evidence entries for the same issue.
4. The invalid input yields a clear required-field error, and the separate existing issue still matches its baseline fields.
5. Repeat reads agree with the expected schema. A documented idempotent submission returns its prior outcome without another issue or evidence receipt.

### Negative / recovery cases

- Use the documented missing-required-field input on a separate fixture issue. The response names the invalid field and a fresh read of the existing issue returns the same ID, state and evidence.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Documented operation schemas and resulting issue state agree with UI.
- Role-specific transitions produce correct durable audit/evidence and no silent mutation.
- Input error and documented duplicate/retry behavior are explicit and preserve state.

### Fail criteria

- Undocumented schema drift, missing audit or status inconsistent with actual issue.
- Invalid input silently changes an issue or repeat behavior contradicts documented contract.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Build and schema version, redacted response summaries, issue/receipt IDs, UI and audit transition captures.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
