---
type: "Soulsteads Test Case"
title: "MGR-SETUP-09: Recipe verification"
description: "Executable Soulsteads test case MGR-SETUP-09."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-SETUP-09"
x-soulsteads-source: "journeys/22-manager-guided-setup.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 121
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["MGR-SETUP-08"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager", "Workboard", "Forge"]
x-soulsteads-role: "Fixture worker and independent reviewer"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-SETUP-09: Recipe verification

Source: [journeys/22-manager-guided-setup.md](../journeys/22-manager-guided-setup.md)

Depends on: [MGR-SETUP-08](MGR-SETUP-08.md)

**User job:** Prove whole job works

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager, Workboard, Forge

**Role:** Fixture worker and independent reviewer

**Severity:** P0

### Preconditions / fixtures

- Synthetic local project and one harmless release-checklist/triage/docs checker recipe; no actual GitHub actions.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Pick documented recipe and inspect acceptance prerequisites, products and role assignments
2. Initialize actual fixture workflow/issue through supported component routes; confirm exact IDs
3. Run task to produce local harmless report, verify expected contents/digest and link to review evidence
4. Exercise a harmless known fixture validation failure and observe reason, current owner and recovery instructions
5. Fix fixture problem within delegated scope and rerun; compare actual output and status, independent review checks result


### Expected results

1. The recipe names its prerequisites, products and role assignments.
2. The actual fixture workflow or issue has recorded IDs in its owning component.
3. The harmless report has the expected contents/digest and is linked as review evidence.
4. The known validation failure identifies its reason, owner and recovery.
5. The authorized fix and rerun produce the expected output and an independently reviewed status.

### Negative / recovery cases

- Cause the planned validation failure; the owner and reason remain visible until the corrected rerun produces actual evidence.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Recipe completion requires actual inspectable evidence and independent review
- Failure reason, owner and corrective next step clear; recovery produces verified result
- Unsupported direct integration recorded and manual handoff counted

### Fail criteria

- Template import or plan reported as complete, no output/criteria, stalled failure, or unauthorized real publication
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Recipe/run/issue IDs, report digest, failure/recovery, reviewer decision and friction count.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
