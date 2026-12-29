---
type: "Soulsteads Test Case"
title: "START-01: Canonical install path"
description: "Executable Soulsteads test case START-01."
tags: ["soulsteads", "test-case", "onboarding", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "START-01"
x-soulsteads-source: "journeys/01-discovery-and-first-entry.md"
x-soulsteads-phase: "onboarding"
x-soulsteads-order: 4
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["WEB-03"]
x-soulsteads-evidence: ["log", "screenshot", "observed-result"]
x-soulsteads-products: ["Website", "Manager", "Harness", "Messaging", "Workboard"]
x-soulsteads-role: "First-time operator on a supported clean host"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# START-01: Canonical install path

Source: [journeys/01-discovery-and-first-entry.md](../journeys/01-discovery-and-first-entry.md)

Depends on: [WEB-03](WEB-03.md)

**User job:** Install one wedge without choosing between contradictory commands.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Website, Manager, Harness, Messaging, Workboard

**Role:** First-time operator on a supported clean host

**Severity:** P0

### Preconditions / fixtures

- Fresh supported disposable ordinary-user host, exact public website/README revision and published release manifest, no existing executable/state; approved canonical curl path and documented platform requirements.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Follow website quickstart only.
2. Record prerequisites discovered late.
3. Start product as ordinary user.
4. Open UI and reach first artifact.

### Expected results

1. Following the public quickstart resolves to one canonical path for the selected product and version.
2. Platform and runtime prerequisites needed by the fixture are visible before installation, with any late discovery recorded as a gap.
3. The supported release or labeled source path starts successfully under the documented non-administrator workflow.
4. The first screen offers a meaningful next action and the tester can open the first actual artifact it produces.

### Negative / recovery cases

- Check a documented unsupported-prerequisite lane separately without committing changes; missing or incomplete transfer is not success without visible receipt and installed artifact. Restore prerequisite only within isolated host, rerun approved canonical path and verify actual artifact/first operation.

### Pass criteria

- One canonical command/path.
- Platform limits stated before install.
- First screen names next action.

### Fail criteria

- README/website/release commands disagree.
- Source build required despite prebuilt binary.
- Root/systemd/PostgreSQL/Podman requirement discovered only by failure.

### Blocked criteria

- Block missing test host/architecture, approved install, network or required backend/engine; unsupported platform remains explicitly identified and not reported as a failed supported install.

### Evidence

- Exact quickstart URL/command, OS/arch/version, release/asset digest, sanitized installer receipt, app or CLI first-use artifact, elapsed time and prerequisite discovery.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Stop/uninstall fixture only via documented supported route, preserve actual evidence; do not change real host services.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
