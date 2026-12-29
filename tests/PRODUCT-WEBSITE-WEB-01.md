---
type: "Soulsteads Test Case"
title: "PRODUCT-WEBSITE-WEB-01: Five-second category test"
description: "Executable Soulsteads test case PRODUCT-WEBSITE-WEB-01."
tags: ["soulsteads", "test-case", "discovery", "human"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WEBSITE-WEB-01"
x-soulsteads-source: "products/website.md"
x-soulsteads-phase: "discovery"
x-soulsteads-order: 207
x-soulsteads-automation-class: "human"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["url", "screenshot", "tester-observation"]
x-soulsteads-products: ["Website"]
x-soulsteads-role: "Prospective team owner or evaluator"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WEBSITE-WEB-01: Five-second category test

Source: [products/website.md](../products/website.md)

**Related journey:** [WEB-01](../tests/WEB-01.md) (same user capability, independently scoped product check).

**User job:** A team lead decides whether Soulsteads fits their problem.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website

**Role:** Prospective team owner or evaluator

**Severity:** P1

### Preconditions / fixtures

- Unaided unfamiliar human tester; public website exact URL and date; no coaching or source checkout. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Show hero at default desktop viewport for five seconds, then obscure the page; record unprompted description
2. Ask who uses it and what a team accomplishes; do not supply product names
3. Present a first-agent chat job and a shared review task; ask where tester would click first
4. Return to page and follow chosen card/link, verifying real public quickstart and whether it leads to a runnable released product or labeled preview
5. Record discovery time, unanswered questions and exact page wording; repeat with another tester if available
6. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. The tester's unprompted description identifies coordinated team or shared agent work, with the first words and any confusion captured verbatim.
2. The tester identifies a plausible user or team role and one outcome that role can obtain through Soulsteads.
3. The tester points to an initial action for both a chat with an agent and a shared review task, with any misleading choice recorded separately.
4. The selected public link reaches documentation for a runnable published first use or identifies the destination as a preview before adoption.
5. The notes identify time to a plausible action, exact wording that informed it, and any unanswered questions per tester.
6. Reopening the chosen URL leads to the recorded product and release or preview state. A website visit alone produces no installation result.

### Negative / recovery cases

- In the labeled-preview fixture, follow the first agent or shared-review link and record whether the preview label appears before the tester would try the install. Classify an unlabeled unavailable feature against the surrounding claim.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Description identifies shared/team agent work rather than solely personal chatbot
- Tester can name a plausible first outcome for their role
- First click leads to a truthful runnable wedge or clearly labeled preview
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- Tester cannot identify audience or says only chatbot/model/monitor
- Architecture is dominant and next useful action cannot be found
- Unsupported or source-only capability presented as released
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact site screenshot, anonymized verbatim answers, click targets, time and build/maturity observations. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
