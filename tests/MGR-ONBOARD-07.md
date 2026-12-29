---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-07: Empty console first action"
description: "Executable Soulsteads test case MGR-ONBOARD-07."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-07"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 107
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-06"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "First-time signed-in owner"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-07: Empty console first action

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-06](MGR-ONBOARD-06.md)

**User job:** Add first team tool from empty state

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** First-time signed-in owner

**Severity:** P1

### Preconditions / fixtures

- Just-installed version appropriate signed-in console with only local resource, no remote enrollments.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open Overview; record visible copy and primary first action before scrolling
2. Open Machines and Agents; verify local console and no invented profile count
3. Follow first-team-tool CTA or documented Setup/Software link and identify next fields
4. Cancel from the setup preview, verify original inventory remains
5. Use keyboard and compact screen to reach same next action; note if any unsupported UI route requires CLI


### Expected results

1. Overview distinguishes a running Manager from an empty team inventory and offers a next action.
2. Machines identifies the local console and Agents does not invent a profile.
3. The CTA or documented link reaches a supported first-tool path and its required fields.
4. Cancel returns to unchanged inventory.
5. The same next action is reachable by keyboard and compact layout; CLI-only gaps are recorded.

### Negative / recovery cases

- Cancel the first-tool preview and return to Overview; the original local console and empty inventory remain unchanged.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Fresh state explains running Manager vs no enrolled agents
- Next action names useful first product and supported path
- Cancel/return and mobile navigation keep correct empty inventory

### Fail criteria

- Fresh console looks broken/ready for all apps, hidden or misleading CTA, wrong first profile required
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Empty Overview, Machines, Agents, next action and cancel/return desktop and mobile.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
