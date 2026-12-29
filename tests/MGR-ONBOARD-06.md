---
type: "Soulsteads Test Case"
title: "MGR-ONBOARD-06: Legacy access-key sign-in"
description: "Executable Soulsteads test case MGR-ONBOARD-06."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "MGR-ONBOARD-06"
x-soulsteads-source: "journeys/21-manager-first-onboarding.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 106
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["MGR-ONBOARD-05"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Agent Manager"]
x-soulsteads-role: "Owner of a legacy access-key fixture"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# MGR-ONBOARD-06: Legacy access-key sign-in

Source: [journeys/21-manager-first-onboarding.md](../journeys/21-manager-first-onboarding.md)

Depends on: [MGR-ONBOARD-05](MGR-ONBOARD-05.md)

**User job:** Sign in to older install

**Human gate:** false (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Agent Manager

**Role:** Owner of a legacy access-key fixture

**Severity:** P1

### Preconditions / fixtures

- Actual current published legacy-key Manager (record exact asset digest; currently v0.2.0 path) in fresh test state; separate owner-enrolled source fixture only when supported.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open access-key install
2. Find key help
3. Wrong key then correct key
4. Opt into owner account if offered


### Expected results

1. The installed build shows its access-key sign-in screen.
2. Help identifies the documented private key location and recovery route.
3. An incorrect key is rejected and the correct fixture key reaches the console.
4. If the build offers owner enrollment, its opt-in flow and resulting session are identified.

### Negative / recovery cases

- Enter incorrect disposable key via normal supported UI, verify reason and where to obtain host proof; retry once with correct key privately. If optional owner migration offered, inspect preview/cancel, no real credential replacement.

### Pass criteria

- Key location/recovery clear
- Session behavior clear

### Fail criteria

- Wrong-key dead end

### Blocked criteria

- Required local owner-issued key or exact legacy build unavailable; owner-code lane is separately qualified and not assumed published.

### Evidence

- Blank login/help, wrong-key feedback without value, signed-in local resource, session behavior, optional migration availability/cancel.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Sign out, stop disposable service and retain screenshot with no secrets.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
