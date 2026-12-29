---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-03: Per-test session evidence"
description: "Executable Soulsteads test case HARNESS-RUN-03."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-03"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 151
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Harness", "Test Plan"]
x-soulsteads-role: "Executor recording results and independent reviewer inspecting linked artifacts"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-03: Per-test session evidence

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-02](HARNESS-RUN-02.md)

**User job:** Prove each result

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Test Plan

**Role:** Executor recording results and independent reviewer inspecting linked artifacts

**Severity:** P1

### Preconditions / fixtures

- Exact plan SHA, isolated run directory, test runner session, local CLI/API fixtures and a disposable live browser UI; one case of each automation class.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Select four named cases (static, CLI, API and browser) from the generated inventory, capturing expected criteria and gate status.
2. Start each case only with its own fixture prerequisites; record session ID, build or document SHA, start time and execution type.
3. Observe each documented action using the designated interface, collecting local logs, response status or UI captures and actual observed outcomes.
4. Compare artifacts to named criteria and mark each individual result pass, fail or blocked with reason; associate every result to its session and test ID.
5. Export the documented structured result format and independently open evidence references to confirm linkage and time ordering.

### Expected results

1. The four manifest cases are identifiable by ID and report their distinct execution type, acceptance criteria and human gate before work.
2. Each admitted run records the correct fixture prerequisites, build or document SHA, session ID and timestamp.
3. Observations from the designated interface identify each action's actual outcome with resolving logs, response evidence or live UI captures.
4. Each case has one explicit pass, fail or blocked result supported by its named criteria, with a reason tied to the session ID.
5. The structured export can be read independently and its artifact references resolve to the same case, session and event order.

### Negative / recovery cases

- Use a disposable result record pointing to a missing log for one selected execution lane. Review marks that case blocked or failed with the missing reference named, while the other three results retain their own evidence.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Four distinct execution types produce individually identifiable results.
- Evidence references resolve and each outcome explains the assessed criteria and exact build.
- Missing fixture or evidence becomes blocked or failed, not a prose-only pass.

### Fail criteria

- Result cannot be traced to case, session or actual observed evidence.
- A screenshot or document review is presented as a different execution type, or unsupported pass is asserted.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Session/test IDs, timestamps, observed observations, artifact paths/hashes, redacted structured results and reference checks.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
