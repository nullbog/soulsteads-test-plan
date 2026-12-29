---
type: "Soulsteads Test Case"
title: "DOC-DETAIL-01: Executable docs examples"
description: "Executable Soulsteads test case DOC-DETAIL-01."
tags: ["soulsteads", "test-case", "28-docs-examples-and-support", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "DOC-DETAIL-01"
x-soulsteads-source: "journeys/28-docs-examples-and-support.md"
x-soulsteads-phase: "28-docs-examples-and-support"
x-soulsteads-order: 178
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["All product guides and CLIs"]
x-soulsteads-role: "New operator using a clean shell"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# DOC-DETAIL-01: Executable docs examples

Source: [journeys/28-docs-examples-and-support.md](../journeys/28-docs-examples-and-support.md)

**User job:** Copy commands that work

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** All product guides and CLIs

**Role:** New operator using a clean shell

**Severity:** P1

### Preconditions / fixtures

- Exact public README/quickstart and corresponding release artifact or separately labeled source checkout; fresh supported disposable machine for each chosen product.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Locate canonical install path from README, capture exact URL/document revision and prerequisites, distinguishing CLI/service/source outcome.
2. Copy documented command verbatim into isolated approved fixture after inspecting source; record actual exit and observable successful receipt/installed artifact.
3. Complete one real harmless first-use operation with documented next steps and check expected output or UI; do not substitute the demo when normal install claimed.
4. Follow linked help/troubleshooting for missing prerequisite on separate fixture or documented unsupported lane; record actionable outcome.
5. Repeat separately for advertised release and source where applicable, compare command behavior and labels, and file precise stale-doc observations.

### Expected results

1. The source link, revision and prerequisite list identify what the command is supposed to install and start.
2. The copied command produces the documented receipt and artifact at the expected location with the recorded exit code.
3. The new installation completes the stated user task and produces the expected first output without relying on a separately prepared demo.
4. The help link explains the actual missing dependency, eligible platform or corrective command and prevents a false success claim.
5. Release and source records identify their own versions and behavior. Each discrepancy points to the precise stale instruction.

### Negative / recovery cases

- Run the example without one required tool. The documented prerequisite resolves that failure and the example then reaches its stated checkpoint.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Exact documented supported command works and verified artifact/first operation match claims.
- Links and prerequisites are accurate; release/source outcomes clearly labeled.
- Blocked platform or failed transfer is explicit and not reported successful.

### Fail criteria

- Command stale, wrong artifact/path or expected output unavailable despite supported fixture.
- Source-only feature or a binary receipt falsely proves released first-use workflow.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Document/commit URLs, exact commands, platform, asset digest and receipt, actual first-use output/error and screenshots.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
