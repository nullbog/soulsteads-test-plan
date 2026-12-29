---
type: "Soulsteads Test Case"
title: "PRODUCT-WEBSITE-WEB-03: Mobile discovery"
description: "Executable Soulsteads test case PRODUCT-WEBSITE-WEB-03."
tags: ["soulsteads", "test-case", "discovery", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-WEBSITE-WEB-03"
x-soulsteads-source: "products/website.md"
x-soulsteads-phase: "discovery"
x-soulsteads-order: 209
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-WEBSITE-WEB-02"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Website", "Messaging", "Workboard"]
x-soulsteads-role: "Mobile visitor opening a product quickstart"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-WEBSITE-WEB-03: Mobile discovery

Source: [products/website.md](../products/website.md)

Depends on: [PRODUCT-WEBSITE-WEB-02](PRODUCT-WEBSITE-WEB-02.md)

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
