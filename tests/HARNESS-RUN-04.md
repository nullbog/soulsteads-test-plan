---
type: "Soulsteads Test Case"
title: "HARNESS-RUN-04: Browser UI execution"
description: "Executable Soulsteads test case HARNESS-RUN-04."
tags: ["soulsteads", "test-case", "harness", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "HARNESS-RUN-04"
x-soulsteads-source: "journeys/24-harness-test-runner.md"
x-soulsteads-phase: "harness"
x-soulsteads-order: 152
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["HARNESS-RUN-03"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log"]
x-soulsteads-products: ["Harness", "Manager", "Workboard", "Messaging"]
x-soulsteads-role: "UI executor with a fixture owner identity and supported browser lane"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# HARNESS-RUN-04: Browser UI execution

Source: [journeys/24-harness-test-runner.md](../journeys/24-harness-test-runner.md)

Depends on: [HARNESS-RUN-03](HARNESS-RUN-03.md)

**User job:** Drive live UIs

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Harness, Manager, Workboard, Messaging

**Role:** UI executor with a fixture owner identity and supported browser lane

**Severity:** P1

### Preconditions / fixtures

- Actual running disposable Manager, Workboard and Messaging web applications at recorded builds with local browser operator and authorized accounts; synthetic fixture data only.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Open each service using its documented local address and capture the live sign-in or starting screen, confirming version and role.
2. Run one normal supported first-use workflow per app (Manager local inventory, Workboard harmless issue, Messaging harmless local-fixture reply); record resulting object or session.
3. For each, capture desktop and supported compact-width state, primary controls, labels and keyboard focus on the target action.
4. Refresh or reopen each relevant view and confirm the same persisted object or appropriate documented session state.
5. Record an explicit blocked result for missing browsers, provider fixtures or unsupported device lanes; label emulation separate from physical device evidence.

### Expected results

1. Each live local service displays the actual starting screen and the evidence identifies the installed build and intended role.
2. Manager inventory, the Workboard issue and the Messaging reply produce distinct live results with matching object or session IDs.
3. Desktop and compact captures identify the primary action and keyboard focus in both real fixture states.
4. Refreshing or reopening shows the same stored object or the documented session state for that product.
5. Missing lanes have explicit blocked outcomes with concrete prerequisites, and real-device evidence is distinguished from emulation.

### Negative / recovery cases

- Remove the local provider from the disposable Messaging fixture before its browser lane. The browser evidence shows the unavailable reply prerequisite, the case is blocked, and working Manager and Workboard lanes retain their separate results.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Evidence shows actual running product UI and observable workflow results on the stated build.
- Screenshots and accessibility observations cover real primary controls and compact/desktop lanes.
- Unsupported or unavailable paths are separately reported, not substituted by static markup.

### Fail criteria

- Docs, screenshots of mockups or static DOM are treated as running UI.
- Missing result, inaccessible primary action or undocumented loss of state is ignored.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact app builds, browser/version/viewport, live captures and redacted UI observations, record or session IDs, blocked lane reasons.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
