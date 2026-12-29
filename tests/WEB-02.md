---
type: "Soulsteads Test Case"
title: "WEB-02: Choose by task"
description: "Executable Soulsteads test case WEB-02."
tags: ["soulsteads", "test-case", "discovery", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "WEB-02"
x-soulsteads-source: "journeys/01-discovery-and-first-entry.md"
x-soulsteads-phase: "discovery"
x-soulsteads-order: 2
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["WEB-01"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Website", "Workboard"]
x-soulsteads-role: "Prospective adopter comparing product entry points"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# WEB-02: Choose by task

Source: [journeys/01-discovery-and-first-entry.md](../journeys/01-discovery-and-first-entry.md)

Depends on: [WEB-01](WEB-01.md)

**User job:** Find the right tool for chat, shared work, approvals, skills,

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website, Workboard

**Role:** Prospective adopter comparing product entry points

**Severity:** P1

### Preconditions / fixtures

- Public website, exact date/revision when available, released READMEs and known build lanes; tasks chat, shared work, approval, skills, scheduling, and fleet.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record all visible product cards and unfiltered count
2. Select every task filter one by one; compare resulting visible products and count to documented roles, then clear filter
3. Choose appropriate card for each concrete task and follow install or docs link
4. Compare card claims about editable UI, product type, version and runnable first use against exact released README and actual running released UI if available
5. Open same product source lane separately and record divergent behavior; never infer release from source
6. At adoption point locate actual demo/screenshot or documented example and its version/context

### Expected results

1. The unfiltered inventory records the complete visible card identities and total before any selection.
2. Each selected filter shows the expected products for its documented task and an accurate count. Clearing restores the original inventory.
3. The card selected for each fixture task leads to the corresponding install or usage documentation.
4. Verified release behavior supports the card's platform, version and first-use claims, including whether editing is available in the tested Workboard build.
5. The source-only run is recorded on a separately named build with each observed difference from the released path.
6. The adoption point presents a usable example or actual product proof with a version or context that lets the reader tell which build it represents.

### Negative / recovery cases

- On the release with a read-only board, follow the chosen card and attempt the ordinary documented first edit. Compare the controls to the linked release claim and record an edit advertised only by source as a mismatch.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Each filter produces meaningful task-specific results or transparently explains equal results
- Card gives meaningful audience, first job, platform, maturity and next step
- Workboard editable behavior and other claims accurately reflect tested build; source-only labeled

### Fail criteria

- No-op filter/count mismatch or wrong task mapping
- Broken install link, contradictory release capability or missing decision-point example
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Filter screenshots and counts, product/link matrix, exact released vs source build and actual UI or blocked reason.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
