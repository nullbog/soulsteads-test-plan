---
type: "Soulsteads Test Case"
title: "SCALE-01: Many issues/runs/approvals"
description: "Executable Soulsteads test case SCALE-01."
tags: ["soulsteads", "test-case", "15-scale-and-concurrency", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "SCALE-01"
x-soulsteads-source: "journeys/15-scale-and-concurrency.md"
x-soulsteads-phase: "15-scale-and-concurrency"
x-soulsteads-order: 76
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Forge", "Gateway"]
x-soulsteads-role: "Operator of a bounded populated fixture"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# SCALE-01: Many issues/runs/approvals

Source: [journeys/15-scale-and-concurrency.md](../journeys/15-scale-and-concurrency.md)

**User job:** Scan real team volume

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard, Forge, Gateway

**Role:** Operator of a bounded populated fixture

**Severity:** P1

### Preconditions / fixtures

- Disposable instances seeded through supported fixtures with at least 100 harmless records, distinct titles/IDs; Manager and native product surfaces assessed independently.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record fixture dataset size, exact product build, hardware and actual count available to selected role.
2. Open board/catalog/activity and identify page/list total, search and filters without modifying records.
3. Search a known exact record and a known absent fixture label; compare results with seeded data.
4. Change supported filters, sort and page or jump controls, then clear them and confirm total returns.
5. Repeat on narrow viewport and authorized physical phone when available; inspect long title wrapping, reachability and clear empty results.

### Expected results

1. The reference counts distinguish total seeded records from those visible to the selected identity on this build and machine.
2. The product shows the role's correct total and initial page. Search and filter controls are reachable without opening an edit form.
3. The known identifier resolves to exactly the seeded record. The absent label produces a clear empty result with a way to reset.
4. Filters return the predicted subset. Traversing pages in stable order neither skips nor repeats IDs. Clearing filters restores the original visible count.
5. Long names wrap or expand without covering controls. The user can clear an empty search and reach the next page on each recorded device.

### Negative / recovery cases

- Filter the last page down to a single item and then clear the filter. The original count returns and the same object is discoverable by ID.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Counts, filters and queried IDs agree with fixture
- Primary action and record distinction remain reachable on desktop and mobile
- No-match result is different from empty dataset and pagination state is understandable

### Fail criteria

- Missing/duplicate rows, misleading totals or truncated identities prevent selection
- Narrow layout hides essential controls or becomes unusable
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Fixture seed manifest/count, query expected/observed table, desktop/mobile viewport and result screenshots.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
