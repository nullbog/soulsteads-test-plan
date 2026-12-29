---
type: "Soulsteads Test Case"
title: "ONBOARD-03: Canonical install path"
description: "Executable Soulsteads test case ONBOARD-03."
tags: ["soulsteads", "test-case", "17-install-and-onboarding", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "ONBOARD-03"
x-soulsteads-source: "journeys/17-install-and-onboarding.md"
x-soulsteads-phase: "17-install-and-onboarding"
x-soulsteads-order: 85
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["ONBOARD-02"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Website", "Manager", "Messaging", "Workboard"]
x-soulsteads-role: "First-time installer on a clean account"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# ONBOARD-03: Canonical install path

Source: [journeys/17-install-and-onboarding.md](../journeys/17-install-and-onboarding.md)

Depends on: [ONBOARD-02](ONBOARD-02.md)

**User job:** Install without contradictory instructions

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website, Manager, Messaging, Workboard

**Role:** First-time installer on a clean account

**Severity:** P0

### Preconditions / fixtures

- Clean supported user account, published product README and release manifest; no checkout/installed binary.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Start at website/README and locate canonical curl command and explicit outcome
2. Inspect URL and arguments; approved run in disposable fixture, capture exact receipt and elapsed time
3. Confirm installed binary/digest and CLI-only/service distinction; empty/failed pipeline is not success
4. Open actual app or first CLI action using printed instructions; confirm version-specific sign-in
5. Compare alternate Homebrew/archive route separately; record conflicting links or version pins

### Expected results

1. The product page has one identifiable primary install route and explains whether it installs a CLI, prepares state or starts a service.
2. The approved command completes with a product-specific receipt, elapsed time and an actual installation path.
3. The installed file matches its release digest or recorded source build. Only the service path claims a running listener.
4. The printed command or address works on that build, and the documented sign-in or first CLI operation succeeds.
5. Each alternative has independent version and outcome evidence. Divergent pins and broken instructions are visible in the comparison.

### Negative / recovery cases

- Interrupt the disposable download before setup. No success confirmation or duplicate service appears, and repeating the documented path installs one working copy.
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
