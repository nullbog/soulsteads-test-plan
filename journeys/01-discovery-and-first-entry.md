---
type: "Test Journey"
title: "Discovery and first entry"
description: "Soulsteads test plan concept: Discovery and first entry."
tags: ["soulsteads", "test-plan", "journeys"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "journeys/01-discovery-and-first-entry.md"
---

# Discovery and first entry

A new team understands the category, chooses the right wedge, installs it, and reaches a first artifact.



## WEB-01: Five-second category test

**User job:** A team lead decides whether Soulsteads fits their problem.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website

**Role:** Prospective team owner or evaluator

**Severity:** P1

### Preconditions / fixtures

- Unaided unfamiliar human tester; public website exact URL and date; no coaching or source checkout.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Show hero at default desktop viewport for five seconds, then obscure the page; record unprompted description
2. Ask who uses it and what a team accomplishes; do not supply product names
3. Present a first-agent chat job and a shared review task; ask where tester would click first
4. Return to page and follow chosen card/link, verifying real public quickstart and whether it leads to a runnable released product or labeled preview
5. Record discovery time, unanswered questions and exact page wording; repeat with another tester if available

### Expected results

1. The tester's unprompted description identifies coordinated team or shared agent work, with the first words and any confusion captured verbatim.
2. The tester identifies a plausible user or team role and one outcome that role can obtain through Soulsteads.
3. The tester points to an initial action for both a chat with an agent and a shared review task, with any misleading choice recorded separately.
4. The selected public link reaches documentation for a runnable published first use or identifies the destination as a preview before adoption.
5. The notes identify time to a plausible action, exact wording that informed it, and any unanswered questions per tester.

### Negative / recovery cases

- In the labeled-preview fixture, follow the first agent or shared-review link and record whether the preview label appears before the tester would try the install. Classify an unlabeled unavailable feature against the surrounding claim.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Description identifies shared/team agent work rather than solely personal chatbot
- Tester can name a plausible first outcome for their role
- First click leads to a truthful runnable wedge or clearly labeled preview

### Fail criteria

- Tester cannot identify audience or says only chatbot/model/monitor
- Architecture is dominant and next useful action cannot be found
- Unsupported or source-only capability presented as released
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Exact site screenshot, anonymized verbatim answers, click targets, time and build/maturity observations.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## WEB-02: Choose by task

**User job:** Find the right tool for chat, shared work, approvals, skills,

**Human gate:** false (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website, Workboard

**Role:** Prospective adopter comparing product entry points

**Severity:** P1

### Preconditions / fixtures

- Public website, exact date/revision when available, released READMEs and known build lanes; tasks chat, shared work, approval, skills, scheduling, and fleet.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Record all visible product cards and unfiltered count
2. Select every task filter one by one; compare resulting visible products and count to documented roles, then clear filter
3. Choose appropriate card for each concrete task and follow install or docs link
4. Compare card claims about editable UI, product type, version and runnable first use against exact released README and actual running released UI if available
5. Open same product source lane separately and record divergent behavior; never infer release from source
6. At adoption point locate actual demo/screenshot or documented example and its version/context

### Expected results

1. The unfiltered inventory records the complete visible card identities and total before any selection.
2. Each selected filter shows the expected products for its documented task and an accurate count. Clearing restores the original inventory.
3. The card selected for each fixture task leads to the corresponding install or usage documentation.
4. Verified release behavior supports the card's platform, version and first-use claims, including whether editing is available in the tested Workboard build.
5. The source-only run is recorded on a separately named build with each observed difference from the released path.
6. The adoption point presents a usable example or actual product proof with a version or context that lets the reader tell which build it represents.

### Negative / recovery cases

- On the release with a read-only board, follow the chosen card and attempt the ordinary documented first edit. Compare the controls to the linked release claim and record an edit advertised only by source as a mismatch.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Each filter produces meaningful task-specific results or transparently explains equal results
- Card gives meaningful audience, first job, platform, maturity and next step
- Workboard editable behavior and other claims accurately reflect tested build; source-only labeled

### Fail criteria

- No-op filter/count mismatch or wrong task mapping
- Broken install link, contradictory release capability or missing decision-point example
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Filter screenshots and counts, product/link matrix, exact released vs source build and actual UI or blocked reason.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## WEB-03: Mobile discovery

**User job:** Evaluate Soulsteads from phone.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Website, Messaging, Workboard

**Role:** Mobile visitor opening a product quickstart

**Severity:** P1

### Preconditions / fixtures

- Actual public website, emulated 390x844 and 320x640 mobile browsers; physical phone lane if authorized.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. Load page at 390x844 with browser chrome visible; locate hero and primary action
2. Open mobile menu, navigate with touch and close; test outside dismiss or Escape where supported
3. Follow Messaging quickstart and return, then Workboard quickstart; record scroll/click path and correct destination
4. Repeat 320px width and 200% browser zoom, checking no clipped primary action or unreadable code block
5. On physical phone if available repeat menu and first click, clearly distinguish emulation from actual device

### Expected results

1. At 390×844 the hero and primary action fit the viewport and the action is reachable by scrolling naturally.
2. Touch navigation opens and dismisses the compact menu, and focus returns to a usable control on dismissal.
3. Both quickstart links reach the intended product, and returning lets the tester locate the other link without recovering from hidden navigation.
4. At 320 px and 200% zoom the primary action remains reachable and code is readable, using internal code scrolling where needed.
5. The real phone result, when available, records device and browser separately from emulation and confirms the same menu and first-click outcome.

### Negative / recovery cases

- Dismiss the menu at 320 px and reopen it by touch. The menu trigger is reachable again and both quickstart destinations still open in the intended order.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Menu usable, focus returns and no document horizontal overflow
- Both first-use links reachable without hidden or misleading actions
- Code block/content readable and actual device lane separately labeled

### Fail criteria

- Menu obscures or traps action; overflow hides content
- Wrong or buried quickstart; emulated screenshot passed off as physical
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Capture actual browser screenshots, viewport/DPR and device label, menu states and both link destinations.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:

## START-01: Canonical install path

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
