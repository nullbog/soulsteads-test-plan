---
type: "Soulsteads Test Case"
title: "PRODUCT-WORKBOARD-BOARD-04: Evidence validation trap"
description: "Executable Soulsteads test case PRODUCT-WORKBOARD-BOARD-04."
tags: ["soulsteads", "test-case", "workboard", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WORKBOARD-BOARD-04"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 213
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-WORKBOARD-BOARD-03"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Workboard"]
x-soulsteads-role: "Assigned submitter and independent evidence reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WORKBOARD-BOARD-04: Evidence validation trap

Source: [products/workboard.md](../products/workboard.md)

Depends on: [PRODUCT-WORKBOARD-BOARD-03](PRODUCT-WORKBOARD-BOARD-03.md)

**Related journey:** [BOARD-04](../tests/BOARD-04.md) (same user capability, independently scoped product check).

**User job:** Submit evidence without losing work.

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard

**Role:** Assigned submitter and independent evidence reviewer

**Severity:** P0

### Preconditions / fixtures

- Actual isolated Workboard issue In progress; fixture worker role and harmless evidence file with known digest. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open assigned issue and inspect required submission fields and next actor
2. Enter summary, first evidence reference and description; record values
3. Add extra evidence row but leave untouched, press submit once; observe either accepted valid payload or explicit field validation
4. If validation occurs, verify original values intact, correct or remove empty row and submit once
5. Open issue/reviewer view and compare evidence reference, summary and expected digest; verify workflow state and next actor
6. Reload issue and check no duplicate evidence or silent lost submission
7. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. The assigned issue identifies the submitter, the expected evidence fields and the next reviewer.
2. The form shows the entered summary and first evidence reference and description exactly as entered.
3. An untouched optional row is omitted from a successful submission, or the form focuses the invalid row with an actionable message.
4. After any validation error the earlier values remain visible. Correcting the extra row results in a single accepted submission.
5. The reviewer sees the stored summary, matching evidence reference and expected digest, with the issue in its review state.
6. After reload the issue has one submission with the same evidence and review state.
7. An independent reviewer reload confirms the same submission ID, evidence digest and issue state. Any external evidence hosting has its own availability result.

### Negative / recovery cases

- If a blank extra row triggers validation, remove that row and resubmit once. The saved record contains exactly the original filled reference and summary and advances to the reviewer.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Untouched optional blank row ignored or focused actionable validation
- Previously entered reference and summary survive error
- Exactly one expected submission and reviewer-visible evidence with correct state
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- Silent no-op or issue remains In progress without reason
- Evidence discarded, duplicate submission or wrong artifact/result
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Before/validation/corrected/reviewer screenshots, issue ID and evidence digest, status after reload. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
