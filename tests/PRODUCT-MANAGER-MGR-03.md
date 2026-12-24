---
type: "Soulsteads Test Case"
title: "PRODUCT-MANAGER-MGR-03: Health truth"
description: "Executable Soulsteads test case PRODUCT-MANAGER-MGR-03."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MANAGER-MGR-03"
x-soulsteads-source: "products/manager.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 197
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-MANAGER-MGR-02"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MANAGER-MGR-03: Health truth

Source: [products/manager.md](../products/manager.md)

Depends on: [PRODUCT-MANAGER-MGR-02](PRODUCT-MANAGER-MGR-02.md)

**Related journey:** [MGR-03](../tests/MGR-03.md) (same user capability, independently scoped product check).

**User job:** Know what is reachable, observed, controlled, needs setup.

### Steps

1. Register Workboard, Messaging, Forge, Gateway, Skillstore, Router,
   Homes, Harness.
2. Stop one service, break one path, misconfigure one app URL.
3. Compare Overview, Agents, Machines, Services, Applications.
4. Follow finding fix links.

### Pass criteria

- Health consistent across pages.
- Finding explains missing/unreadable/unconfigured path.
- Services distinguishes reachable from systemd-controlled.

### Fail criteria

- Overview Need attention while Applications green with no explanation.
- Path unavailable with TCP open and no reason/fix.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
