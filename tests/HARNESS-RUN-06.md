---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-06: Independent review"
description: "Executable Soulsteads test case HARNESS-RUN-06."
tags: ["soulsteads", "test-case", "harness", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-06"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 154
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-05"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Harness", "Test Plan"]
x-soulsteads-role: "Worker submitting evidence and independently identified read-only reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-06: Independent review

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-05](HARNESS-RUN-05.md)

**User job:** Verify pass claims

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Test Plan

**Role:** Worker submitting evidence and independently identified read-only reviewer

**Severity:** P0

### Preconditions / fixtures

- Worker and separate authorized read-only reviewer; one real local fixture result with complete evidence and one deliberately incomplete evidence packet.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Have worker submit case ID, exact build, observed result and artifact references for both packets.
2. Open the complete packet as reviewer, verify source criteria against evidence and record specific supporting observations.
3. Open incomplete packet, identify the missing artifact or unmet criterion, and record it as not supported rather than accepting a pass.
4. Return the incomplete packet for correction through the ordinary review workflow; worker adds the missing genuine fixture evidence or marks blocked.
5. Reopen the review and record final decision, reviewer identity or role and any residual caveat.

### Expected results

1. Each packet lists its case, exact build, claimed outcome and artifact references under the worker identity.
2. The separate reviewer opens the complete packet and cites specific observed evidence for the named criteria.
3. The incomplete packet has an explicit unsupported finding naming the missing artifact or criterion.
4. The returned packet records the correction request and either links genuine new fixture evidence or records the blocker.
5. The final review shows the decision, reviewer role and caveats while preserving the previous review history.

### Negative / recovery cases

- Provide an otherwise complete packet with a missing artifact reference. The reviewer names the missing item and preserves the rejection history when genuine evidence is added for a later decision.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Review is performed by a separate read-only role.
- Unsupported claims are explicitly rejected or blocked with rationale.
- Only corrected evidence supports a later pass; prior review history remains visible.

### Fail criteria

- Worker self-approval masquerades as independent review.
- Reviewer accepts an absent artifact, ignores unmet criteria or overwrites evidence.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Two packet IDs, role labels, review notes and correction or blocked outcome; sanitised artifact references.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
