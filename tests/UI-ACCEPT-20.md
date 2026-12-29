---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-20: Human discovery and first-use friction"
description: "Executable Soulsteads test case UI-ACCEPT-20."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "human"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-20"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 234
x-soulsteads-automation-class: "human"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Website", "READMEs", "Manager", "Messaging", "Workboard; other products as evaluated"]
x-soulsteads-role: "Three fresh human testers where available; no coaching until a blocker is recorded."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-20: Human discovery and first-use friction

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Decide what to install and finish a first job without a developer translating the UI.

**Products:** Website, READMEs, Manager, Messaging, Workboard; other products as evaluated

**Role:** Three fresh human testers where available; no coaching until a blocker is recorded.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** human

**Severity:** P1

### Preconditions / fixtures

- Exact public website/redacted fixture build, release and source screenshots labeled. Fresh tester not involved in implementing the product. No personal account data.

### Steps

1. Show website hero for five seconds; ask tester to describe audience, product purpose and what they would click. Record their words without prompting.
2. Give tester a concrete job (chat with agent or assign/review a task). Observe first link, product selection and choice of installer; record backtracks, documentation links and time.
3. Have tester follow public curl instructions, read the receipt and reach sign-in; count questions, CLI escapes, manual credentials and prerequisite surprises.
4. Follow supported private remote access and Manager journey to first actual app action; record what the tester thinks is installed vs ready and why.
5. Let tester recover one harmless routine issue (invalid form or disconnected test service) with visible instructions, then complete first task.
6. Compare results across tested people and device lanes; collect specific wording/navigation fixes, not subjective 10/10 without evidence.


### Expected results

1. The tester’s unprompted words capture their understanding of the audience, purpose and next click.
2. The chosen links, product, installer, elapsed time and backtracks are observed and recorded.
3. The tester reaches actual sign-in from the public instructions and friction counts include questions, CLI escapes and surprises.
4. The private-access journey reaches an actual app action and records the tester’s distinction between installed and ready.
5. Visible guidance supports recovery from the harmless issue and the tester completes the first task.
6. Cross-person and device evidence yields specific wording/navigation findings rather than an unsupported subjective score.

### Negative / recovery cases

- Explain that an unimplemented desired feature is a usability gap; no tester coerced into workaround that weakens privacy.
- Automated content audit cannot substitute for human comprehension.

### Pass criteria

- Tester identifies team-agent infrastructure and appropriate starting tool, navigates to install, understands receipt/next step, and completes supported first task independently.
- Time/friction counts and verbatim feedback are recorded; avoid artificial success through coaching.
- Known failures are retained until exact retest evidence corrects them.

### Fail criteria

- Tester chooses wrong product, confuses released vs source, cannot identify next action or needs developer-only knowledge; no actual human test counted as pass.

### Blocked criteria

- No independent human participant or test deployment; static review can be recorded separately.

### Evidence

- Anonymized tester answers, page URLs/build, time and friction counts, actual screenshots with consent, blocker sequence and proposed change.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Remove only disposable environment; preserve anonymized notes, never publish tester identity without permission.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
