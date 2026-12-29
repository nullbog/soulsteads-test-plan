---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-06: Manager enrolls the first machine and agent profile"
description: "Executable Soulsteads test case UI-ACCEPT-06."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-06"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 220
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Manager", "Hermes/OpenClaw/Harness as applicable"]
x-soulsteads-role: "Local owner and test remote host owner; read-only observer if supported."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-06: Manager enrolls the first machine and agent profile

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Start with empty inventory, add a machine/profile, and see what is enrolled and what is merely observed.

**Products:** Manager, Hermes/OpenClaw/Harness as applicable

**Role:** Local owner and test remote host owner; read-only observer if supported.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Two disposable machines with known host identities; Manager installed. Seed only one harmless supported agent profile and test service. No credentials in plan.
- Use exact source/release help; never grant broad control simply to make UI pass.

### Steps

1. Open fresh Overview after sign-in; verify only local console appears and identify Setup/Add machine or documented alternative.
2. Register local profile with real supported kind and name; inspect generated preview/validation, apply only after approval on fixture. Verify one exact profile, resource and displayed owner.
3. Register second authorized test host using hostname/IP or tailnet hostname through supported workflow. Verify host identity confirmation and private credential guidance; no hidden autodiscovery.
4. Open Agents and Machines, compare reporting/reachability/service counts and resource dependencies. Add an observed but unmanaged resource; confirm control is absent or explicitly unavailable.
5. Open supported Hermes/OpenClaw profile view where present; verify enrolled profile and plugin status are distinguished from discovery and actual running.
6. Disconnect second fixture host; confirm stale timestamp/reason and restore connection; records remain distinct with no duplicate identity.


### Expected results

1. Fresh Overview shows only the local console and the supported setup or machine entry point.
2. The approved local profile matches the validated preview, resource and displayed owner.
3. The second host is enrolled with confirmed identity and documented private credential guidance.
4. Agents and Machines distinguish reporting, dependencies and unmanaged observation from control.
5. Where supported, the selected profile and plugin status are distinguished from discovery and runtime state.
6. Disconnect reports stale or unavailable with a timestamp/reason; restore retains distinct stable identities.

### Negative / recovery cases

- Invalid hostname or unsupported component kind handled by validation, with no partial mutation or silent substitution.
- Do not attempt remote actions beyond explicit owner approval; verify read-only view as normal role.

### Pass criteria

- First local and remote records use supported kinds and clear validation, human-readable identity and explicit observation/control state.
- Status consistent across views; unavailable remote host does not appear ready and recovery retains records.
- First profile enrollment is reproducible through visible UI or clearly documented owner-only step.

### Fail criteria

- Manual hidden config required without documentation, wrong machine associated, unsupported kind offered then rejected by generated config, observer granted control, stale status green, or profile silently discovered without approval.

### Blocked criteria

- No second supported test host or authorized private access, no released feature for requested path; local case may pass separately.

### Evidence

- Before/after Overview, generated preview and validation result redacted, enrollment resource IDs, both machine states, disconnect/recovery UI.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only fixture enrollments via documented workflow after review; do not delete real credentials or machine state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
