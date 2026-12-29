---
type: "Soulsteads Test Case"
title: "PRODUCT-MANAGER-MGR-03: Health truth"
description: "Executable Soulsteads test case PRODUCT-MANAGER-MGR-03."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MANAGER-MGR-03"
x-soulsteads-source: "products/manager.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 197
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-MANAGER-MGR-02"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Manager"]
x-soulsteads-role: "Operator observing health across the enrolled fixture services"
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MANAGER-MGR-03: Health truth

Source: [products/manager.md](../products/manager.md)

Depends on: [PRODUCT-MANAGER-MGR-02](PRODUCT-MANAGER-MGR-02.md)

**Related journey:** [MGR-03](../tests/MGR-03.md) (same user capability, independently scoped product check).

**User job:** Know what is reachable, observed, controlled, needs setup.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager

**Role:** Operator observing health across the enrolled fixture services

**Severity:** P0

### Preconditions / fixtures

- Actual Manager and owned disposable native fixture services with known registered resource IDs; local profiles and one known unavailable resource; source/release recorded. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Register Workboard, Messaging, Forge, Gateway, Skillstore, Router,
   Homes, Harness.
2. Stop one service, break one path, misconfigure one app URL.
3. Compare Overview, Agents, Machines, Services, Applications.
4. Follow finding fix links.

### Expected results

1. Each fixture component appears under its exact inventory identity and associated machine or app link.
2. The stopped service, unreadable path and invalid URL each show their own detectable condition.
3. All applicable views agree on the affected resource and distinguish native reachability from systemd control or an observation.
4. Each finding leads to guidance for the actual failed resource or configuration field with a concrete next action.

### Negative / recovery cases

- Stop only approved fixture service or change benign fixture path through documented workflow; verify status difference, restore original state and native first operation.

### Pass criteria

- Health consistent across pages.
- Finding explains missing/unreadable/unconfigured path.
- Services distinguishes reachable from systemd-controlled.

### Fail criteria

- Overview Need attention while Applications green with no explanation.
- Path unavailable with TCP open and no reason/fix.

### Blocked criteria

- Required native test service/host/role unavailable; observe supported lanes only, no real remote operations.

### Evidence

- Known service/resource IDs and actual native state, Overview/Agents/Machines/Services/Applications comparisons before/outage/recovery, timestamps and findings.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Restore fixture configuration/service and remove only disposable enrollments if needed.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
