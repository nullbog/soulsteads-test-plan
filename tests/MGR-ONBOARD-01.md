---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-01: Manager page decision"
description: "Executable Soulsteads test case MGR-ONBOARD-01."
tags: ["soulsteads", "test-case", "manager", "human"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-01"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 101
x-soulsteads-automation-class: "human"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["url", "screenshot", "tester-observation"]
x-soulsteads-products: ["Website", "Agent Manager"]
x-soulsteads-role: "First-time fixture owner and unprompted tester"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-01: Manager page decision

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

**User job:** Decide if Manager is right first install

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website, Agent Manager

**Role:** First-time fixture owner and unprompted tester

**Severity:** P1

### Preconditions / fixtures

- New tester, public umbrella site/repository and Manager README at recorded public URLs; no coaching.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Show first screen for five seconds; ask tester to describe purpose and audience in their words
2. Ask them to identify whether Manager or Messaging is the right start for a single-chat vs fleet job
3. Follow Manager link and locate service install, version/platform and OS prerequisites
4. Ask them to distinguish local console from enrolled machines/agents; record uncertainty and exact page location
5. Ask them what first success looks like before installing, then compare answer with guide


### Expected results

1. The tester describes the page purpose and audience in their own recorded words.
2. The tester identifies an appropriate start for the chat and fleet jobs, or the confusion is recorded.
3. The linked Manager material exposes the service path, version, platform and prerequisites.
4. The tester distinguishes the local console from enrolled machines and agents, with uncertainty recorded.
5. The stated first-success expectation can be compared to the guide’s actual outcome.

### Negative / recovery cases

- If the tester chooses the wrong product, record the misleading page location and whether the documented link lets them recover without coaching.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Tester identifies fleet operator purpose and an appropriate starting product
- Service and CLI-only outcomes, release status, platform fit and limitations are discoverable
- First action and expected console state are explainable without developer help

### Fail criteria

- Hero implies automatic discovery or universal installation
- Tester selects wrong route or cannot tell prerequisite/outcome
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Actual site/README URL, screenshots, anonymized tester answers, click/time and unresolved questions.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
