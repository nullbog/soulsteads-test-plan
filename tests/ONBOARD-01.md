---
type: "Soulsteads Test Case"
title: "ONBOARD-01: Five-second wedge choice"
description: "Executable Soulsteads test case ONBOARD-01."
tags: ["soulsteads", "test-case", "17-install-and-onboarding", "human"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ONBOARD-01"
x-soulsteads-source: "journeys/17-install-and-onboarding.md"
x-soulsteads-phase: "17-install-and-onboarding"
x-soulsteads-order: 83
x-soulsteads-automation-class: "human"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["url", "screenshot", "tester-observation"]
x-soulsteads-products: ["Website"]
x-soulsteads-role: "First-time uncoached visitor"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ONBOARD-01: Five-second wedge choice

Source: [journeys/17-install-and-onboarding.md](../journeys/17-install-and-onboarding.md)

**User job:** Choose correct first product

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website

**Role:** First-time uncoached visitor

**Severity:** P1

### Preconditions / fixtures

- At least one unfamiliar human tester, exact public website hero and two concrete use cases; no coaching.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Show hero five seconds and hide rest; ask tester to explain audience and job
2. Offer a single-agent chat task and ask first click
3. Offer team issue/review task and ask first tool and next component
4. Open chosen product card and verify published route/expected first-use outcome
5. Record wrong choices, time, questions and repeat with additional tester where available

### Expected results

1. The tester describes the intended user and a concrete job without being shown product labels or given a hint.
2. The first click leads to the path for talking to a coding agent. Record the actual choice before correcting it.
3. The tester chooses the shared board for an issue and identifies how a worker or reviewer would participate.
4. The selected card resolves to current instructions and explains the visible result of the first supported action.
5. Each attempt has its own elapsed time, first choice and questions. The initial unprompted result remains visible after coaching.

### Negative / recovery cases

- Offer a second job with a different entry point. A mistaken click is recorded before the tester retraces the path and reaches the intended quickstart.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Human understands team infrastructure and distinguishes solo chat from shared work
- First click matches actual runnable product or accurately labeled preview
- Tester feedback recorded, no model-only comprehension claim

### Fail criteria

- Tester cannot choose or thinks all tools one bundled chatbot, unavailable feature is presented as shipped
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Anonymized tester wording, timestamps, first click and public page capture.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
