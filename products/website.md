---
type: "Product Test Surface"
title: "Website"
description: "Soulsteads test plan concept: Website."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/website.md"
---

# Website

Discovery and catalog truth.



## PRODUCT-WEBSITE-WEB-01: Five-second category test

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

## PRODUCT-WEBSITE-WEB-02: Choose by task

**Related journey:** [WEB-02](../tests/WEB-02.md) (same user capability, independently scoped product check).

**User job:** Find the right tool for chat, shared work, approvals, skills,

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website, Workboard

**Role:** Prospective adopter comparing product entry points

**Severity:** P1

### Preconditions / fixtures

- Public website, exact date/revision when available, released READMEs and known build lanes; tasks chat, shared work, approval, skills, scheduling, and fleet. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record all visible product cards and unfiltered count
2. Select every task filter one by one; compare resulting visible products and count to documented roles, then clear filter
3. Choose appropriate card for each concrete task and follow install or docs link
4. Compare card claims about editable UI, product type, version and runnable first use against exact released README and actual running released UI if available
5. Open same product source lane separately and record divergent behavior; never infer release from source
6. At adoption point locate actual demo/screenshot or documented example and its version/context
7. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. The unfiltered inventory records the complete visible card identities and total before any selection.
2. Each selected filter shows the expected products for its documented task and an accurate count. Clearing restores the original inventory.
3. The card selected for each fixture task leads to the corresponding install or usage documentation.
4. Verified release behavior supports the card's platform, version and first-use claims, including whether editing is available in the tested Workboard build.
5. The source-only run is recorded on a separately named build with each observed difference from the released path.
6. The adoption point presents a usable example or actual product proof with a version or context that lets the reader tell which build it represents.
7. The independently opened product card still targets the recorded version and documentation. The website result distinguishes links from verified product behavior.

### Negative / recovery cases

- On the release with a read-only board, follow the chosen card and attempt the ordinary documented first edit. Compare the controls to the linked release claim and record an edit advertised only by source as a mismatch.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Each filter produces meaningful task-specific results or transparently explains equal results
- Card gives meaningful audience, first job, platform, maturity and next step
- Workboard editable behavior and other claims accurately reflect tested build; source-only labeled
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- No-op filter/count mismatch or wrong task mapping
- Broken install link, contradictory release capability or missing decision-point example
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Filter screenshots and counts, product/link matrix, exact released vs source build and actual UI or blocked reason. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## PRODUCT-WEBSITE-WEB-03: Mobile discovery

**Related journey:** [WEB-03](../tests/WEB-03.md) (same user capability, independently scoped product check).

**User job:** Evaluate Soulsteads from phone.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website, Messaging, Workboard

**Role:** Mobile visitor opening a product quickstart

**Severity:** P1

### Preconditions / fixtures

- Actual public website, emulated 390x844 and 320x640 mobile browsers; physical phone lane if authorized. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Load page at 390x844 with browser chrome visible; locate hero and primary action
2. Open mobile menu, navigate with touch and close; test outside dismiss or Escape where supported
3. Follow Messaging quickstart and return, then Workboard quickstart; record scroll/click path and correct destination
4. Repeat 320px width and 200% browser zoom, checking no clipped primary action or unreadable code block
5. On physical phone if available repeat menu and first click, clearly distinguish emulation from actual device
6. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. At 390×844 the hero and primary action fit the viewport and the action is reachable by scrolling naturally.
2. Touch navigation opens and dismisses the compact menu, and focus returns to a usable control on dismissal.
3. Both quickstart links reach the intended product, and returning lets the tester locate the other link without recovering from hidden navigation.
4. At 320 px and 200% zoom the primary action remains reachable and code is readable, using internal code scrolling where needed.
5. The real phone result, when available, records device and browser separately from emulation and confirms the same menu and first-click outcome.
6. In a fresh mobile tab both recorded destinations still open their respective quickstarts. The record identifies the device, viewport and builds actually seen.

### Negative / recovery cases

- Dismiss the menu at 320 px and reopen it by touch. The menu trigger is reachable again and both quickstart destinations still open in the intended order.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Menu usable, focus returns and no document horizontal overflow
- Both first-use links reachable without hidden or misleading actions
- Code block/content readable and actual device lane separately labeled
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- Menu obscures or traps action; overflow hides content
- Wrong or buried quickstart; emulated screenshot passed off as physical
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Capture actual browser screenshots, viewport/DPR and device label, menu states and both link destinations. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
