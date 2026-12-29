---
type: "Soulsteads Test Case"
title: "ONBOARD-04: First value in one sitting"
description: "Executable Soulsteads test case ONBOARD-04."
tags: ["soulsteads", "test-case", "17-install-and-onboarding", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ONBOARD-04"
x-soulsteads-source: "journeys/17-install-and-onboarding.md"
x-soulsteads-phase: "17-install-and-onboarding"
x-soulsteads-order: 86
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["ONBOARD-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Messaging", "Workboard", "Manager"]
x-soulsteads-role: "First-time team owner"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ONBOARD-04: First value in one sitting

Source: [journeys/17-install-and-onboarding.md](../journeys/17-install-and-onboarding.md)

Depends on: [ONBOARD-03](ONBOARD-03.md)

**User job:** Reach reply/issue/run/approval/skill

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Messaging, Workboard, Manager

**Role:** First-time team owner

**Severity:** P0

### Preconditions / fixtures

- Clean account and chosen single wedge (Messaging or Workboard), exact published build and harmless task.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Start timer before reading public install guide; select supported product path without coaching
2. Install and observe explicit first-use receipt; start service if guide requires
3. Complete normal sign-in and actual first reply or create tracked issue
4. Invite/register second supported identity only through ordinary fixture flow when applicable, record unsupported team role
5. Reload/return next session and verify task/transcript, measure time and manual CLI/credential handoffs

### Expected results

1. The user finds a route that matches the fixture platform and job. The recorded start time includes time spent reading.
2. The receipt identifies the installed product and its next step. The expected service is running before the user tries to connect.
3. A signed-in user receives a correlated agent reply or opens the newly created issue by its assigned key.
4. The second user receives the intended scope or the single-user constraint is recorded without simulating an invitation.
5. Reopening shows the same reply or issue. The final timing includes all required terminal, sign-in and credential handoffs.

### Negative / recovery cases

- Leave the model offline during the initial chat. The guide identifies the unavailable dependency and retains the selected backend after recovery.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Actual useful value within recorded session; time and number of handoffs measurable
- Second identity only if supported with clear boundaries
- Task/transcript retained; no demo-only or package-only success

### Fail criteria

- Installer receipt alone counted useful, unclear next step, unsupported role or hidden external requirement
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Timestamp timeline, exact install receipt, first reply/issue ID, identities redacted and reload.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
