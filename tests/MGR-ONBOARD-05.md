---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-05: Owner enrollment"
description: "Executable Soulsteads test case MGR-ONBOARD-05."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-05"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 105
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-04"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "First-owner fixture operator"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-05: Owner enrollment

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-04](MGR-ONBOARD-04.md)

**User job:** Create owner login safely

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Agent Manager

**Role:** First-owner fixture operator

**Severity:** P0

### Preconditions / fixtures

- Fresh exact source build supporting owner enrollment; separate published legacy-key lane; disposable host-only code and existing account fixture.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open blank first-owner screen, check wording and instructions for obtaining local one-time proof
2. Use documented host command to issue code privately; create chosen or generated fixture credentials
3. Observe normal login after enrollment; sign in and verify local console identity
4. In isolated pending fixture exercise ordinary wrong, expired or reissued code input; show clear recovery, then use valid code once
5. Sign out, relogin and restart same state; existing account remains and setup cannot reset it


### Expected results

1. The first-owner screen explains the required host-local proof on a supporting build.
2. The private command issues a fixture code and the selected account can be created.
3. Normal owner sign-in reaches the local console after enrollment.
4. Wrong, expired or replayed proof is refused with recovery guidance; valid proof works once.
5. Sign-out, relogin and restart retain the existing account without reopening owner setup.

### Negative / recovery cases

- Submit an expired or replayed fixture enrollment proof; it is rejected without replacing the owner, and a fresh supported proof can complete pending setup.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Code-first form and host-owned instructions only on supporting build
- Incorrect/stale proof refused with useful next step; valid enrollment is single-use
- Normal owner login persists and existing key/API paths remain documented

### Fail criteria

- Source-only enrollment presented as released, proof reused, unclear credential type, existing owner changed or signed-out state leaks
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Blank screens, sanitized attempt outcomes, local-console account state, logout/relogin/restart. No credentials recorded.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
