---
type: "Soulsteads Test Case"
title: "OPS-DETAIL-04: Performance budgets"
description: "Executable Soulsteads test case OPS-DETAIL-04."
tags: ["soulsteads", "test-case", "26-upgrade-backup-observability", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "OPS-DETAIL-04"
x-soulsteads-source: "journeys/26-upgrade-backup-observability.md"
x-soulsteads-phase: "26-upgrade-backup-observability"
x-soulsteads-order: 167
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["OPS-DETAIL-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Workboard", "Forge", "Skillstore", "Manager"]
x-soulsteads-role: "Tester measuring declared fixture loads on the specified device lane"
x-soulsteads-severity: "P2"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# OPS-DETAIL-04: Performance budgets

Source: [journeys/26-upgrade-backup-observability.md](../journeys/26-upgrade-backup-observability.md)

Depends on: [OPS-DETAIL-03](OPS-DETAIL-03.md)

**User job:** Stay responsive

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Workboard, Forge, Skillstore, Manager

**Role:** Tester measuring declared fixture loads on the specified device lane

**Severity:** P2

### Preconditions / fixtures

- Supported desktop and mobile viewport/device, known fixture volumes, recorded machine/browser/build; predeclared product-approved latency budgets or exploratory thresholds.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Declare dataset sizes, operations and expected budgets before measuring; explicitly label any provisional targets.
2. Open actual board/catalog/activity view on cold session, record time to first usable content.
3. Repeat known search and detail selection across several runs at fixture volume; record elapsed and count actual responses.
4. Repeat equivalent path on narrow viewport or real phone where available and record device/network.
5. Summarize median/range, slow operations, timeout/partial results and any evidence of unbounded data UI, comparing to declared targets.

### Expected results

1. A recorded pre-test baseline identifies data volume, task operations, timing boundaries and any provisional targets.
2. The first usable cold-start view has a captured elapsed time with its measured build, fixture and status.
3. Repeated searches and detail opens return the correct target and count, each with its own measured latency or failure.
4. The equivalent compact or physical-device path is measurable and attributed to its actual viewport, device and network lane.
5. The summary compares observed median, range, failures and partial loads with the declared targets, including any unusable controls or unbounded data behavior.

### Negative / recovery cases

- Record one intentionally throttled fixture run with its actual timeout or partial state. Restore the original lane and measure the same known query again without discarding the slow result or miscounting the records.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Repeatable measurements scoped to exact build/data/device
- Budgets met or deviations explicitly identified without invented threshold pass
- Functional controls still usable under measured load

### Fail criteria

- Unbounded list or timeout blocks normal user action
- Missing measurement provenance or performance claimed from one static screenshot
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Timing table including sample count, data size and conditions; actual view status, desktop/mobile distinction and flagged budgets.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
