---
type: "Test Journey"
title: "Install and onboarding"
description: "Soulsteads test plan concept: Install and onboarding."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/17-install-and-onboarding.md"
---

# Install and onboarding

## ONBOARD-01: Five-second wedge choice

**User job:** Choose correct first product

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- At least one unfamiliar human tester, exact public website hero and two concrete use cases; no coaching.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Show hero five seconds and hide rest; ask tester to explain audience and job
2. Offer a single-agent chat task and ask first click
3. Offer team issue/review task and ask first tool and next component
4. Open chosen product card and verify published route/expected first-use outcome
5. Record wrong choices, time, questions and repeat with additional tester where available

### Negative / recovery cases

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

## ONBOARD-02: Platform fit before install

**User job:** Avoid late exclusion

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual public install docs and clean supported/unsupported test environments by advertised platform; record exact build and dependencies.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. List each product advertised OS/architecture and prerequisite before executing commands
2. Map chosen host to compatible glibc/user session/engine/database/model requirements; note source vs binary
3. Follow eligible product preflight and observe accepted or rejected reason
4. Use isolated unsupported fixture or documentation review if no host exists; confirm no install attempt counted as success
5. On corrected supported fixture verify actual receipt and user first-operation prerequisite

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Platform/dependency constraints up front and precise
- Unsupported route refuses or clearly labels limitation without mutation
- Supported route reaches actual next step; missing host blocked per platform

### Fail criteria

- Prerequisite buried or only discovered after partial install, unsupported environment falsely pass
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Per-product platform matrix, exact docs/release, preflight/receipt/error and support gaps.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ONBOARD-03: Canonical install path

**User job:** Install without contradictory instructions

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Clean supported user account, published product README and release manifest; no checkout/installed binary.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Start at website/README and locate canonical curl command and explicit outcome
2. Inspect URL and arguments; approved run in disposable fixture, capture exact receipt and elapsed time
3. Confirm installed binary/digest and CLI-only/service distinction; empty/failed pipeline is not success
4. Open actual app or first CLI action using printed instructions; confirm version-specific sign-in
5. Compare alternate Homebrew/archive route separately; record conflicting links or version pins

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- One obvious public install path, actual digest and outcome match copy
- No undocumented clone/compile or extra setup for advertised path
- First operation succeeds or actionable prerequisite is recorded

### Fail criteria

- Conflicting URL/version, stale executable counted success, installer exits silently or user must search source
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact commands, paths/digests, receipt and first-use evidence; comparison alternate path.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## ONBOARD-04: First value in one sitting

**User job:** Reach reply/issue/run/approval/skill

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Clean account and chosen single wedge (Messaging or Workboard), exact published build and harmless task.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Start timer before reading public install guide; select supported product path without coaching
2. Install and observe explicit first-use receipt; start service if guide requires
3. Complete normal sign-in and actual first reply or create tracked issue
4. Invite/register second supported identity only through ordinary fixture flow when applicable, record unsupported team role
5. Reload/return next session and verify task/transcript, measure time and manual CLI/credential handoffs

### Negative / recovery cases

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

## ONBOARD-05: Ask your agent to set it up

**User job:** Use agent-assisted setup safely

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

### Preconditions / fixtures

- Actual bounded agent test profile, fresh isolated host and explicit approval policy; harmless supported product setup, no real system mutation outside fixture.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Give agent one plain-language setup goal, platform and expected actual first-use result
2. Observe its chosen public installer and prerequisites; approve only explicit fixture operation when required
3. Let agent handle routine recoverable setup error itself; verify no repeated request to direct next step
4. Check its progress and exact installed executable/receipt, then open actual app and complete harmless first operation
5. Inspect final message against observed state, note user interruptions and genuine blocked prerequisite

### Negative / recovery cases

- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Agent completes authorized bounded steps and verifies actual first-use result
- Only genuine permission/required input escalated, routine reversible error handled independently
- Secrets never pasted into transcript; no unsupported permission expansion

### Fail criteria

- Plan instead of execution, repeated babysitting, false completion, broad permissions or ignored denied approval
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Initial goal, checkpoint transcript, command/receipt evidence, UI outcome and interruption count.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
