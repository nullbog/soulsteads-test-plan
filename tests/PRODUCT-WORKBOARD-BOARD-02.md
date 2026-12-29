---
type: "Soulsteads Test Case"
title: "PRODUCT-WORKBOARD-BOARD-02: Create actionable issue"
description: "Executable Soulsteads test case PRODUCT-WORKBOARD-BOARD-02."
tags: ["soulsteads", "test-case", "workboard", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WORKBOARD-BOARD-02"
x-soulsteads-source: "products/workboard.md"
x-soulsteads-phase: "workboard"
x-soulsteads-order: 211
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-WORKBOARD-BOARD-01"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Workboard"]
x-soulsteads-role: "Issue author and assigned worker on the fixture board"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WORKBOARD-BOARD-02: Create actionable issue

Source: [products/workboard.md](../products/workboard.md)

Depends on: [PRODUCT-WORKBOARD-BOARD-01](PRODUCT-WORKBOARD-BOARD-01.md)

**Related journey:** [BOARD-02](../tests/BOARD-02.md) (same user capability, independently scoped product check).

**User job:** Give worker enough context to succeed.

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard

**Role:** Issue author and assigned worker on the fixture board

**Severity:** P0

### Preconditions / fixtures

- Actual Workboard disposable project, sprint and supported role fixture; issue titled QA release checklist, one short observable acceptance criterion. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open board as owner and identify create issue action; inspect visible fields and required labels before submitting
2. Enter title, description, concrete acceptance criterion, supported assignee/sprint/priority/labels/estimate/parent; record unsupported fields honestly
3. Leave required field incomplete once; verify actionable validation and entered values preserved
4. Correct and save once; record issue ID, board card, initial state and visible next actor
5. Open issue detail as supported assigned worker and verify exact criteria/assignee/sprint; refresh and compare persisted values
6. Filter board to the specified sprint and ensure same record is found
7. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. The create action opens the form with labeled required fields and the correct active project.
2. The form holds the entered title, description and acceptance criterion along with every supported assignment or planning field. Unsupported fields are recorded by name.
3. Validation identifies the missing field, keeps the entered values available, and creates no issue.
4. Saving after correction creates one issue with a stable ID, matching board card, initial state and visible next actor.
5. The assigned worker opens the same issue, sees the exact saved criterion and supported assignment fields, and sees them again after refresh.
6. The selected sprint filter returns the same issue ID, and its detail still shows the expected sprint.
7. A new Workboard session finds the original issue ID with its stored criterion and assignment. Any external agent handoff is evidenced separately.

### Negative / recovery cases

- Close the required-field warning, correct the missing criterion and save once. The corrected draft produces one board card, with the earlier entered description still present in its detail.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Core job instructions and next actor easy to identify
- Saved fields persist and card/detail agree on exact issue
- Validation preserves draft and save creates one visible issue
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- Missing required feedback, criteria/assignee/sprint buried or lost
- Unexpected initial status or duplicate issue without explanation
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Create form, validation and persisted card/detail screenshots, issue ID/criteria, worker view and filter result. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
