---
type: "Soulsteads Test Case"
title: "PRODUCT-MANAGER-MGR-04: Native app handoff"
description: "Executable Soulsteads test case PRODUCT-MANAGER-MGR-04."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MANAGER-MGR-04"
x-soulsteads-source: "products/manager.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 198
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-MANAGER-MGR-03"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MANAGER-MGR-04: Native app handoff

Source: [products/manager.md](../products/manager.md)

Depends on: [PRODUCT-MANAGER-MGR-03](PRODUCT-MANAGER-MGR-03.md)

**Related journey:** [MGR-04](../tests/MGR-04.md) (same user capability, independently scoped product check).

**User job:** Open team tools from Manager.

### Steps

1. Open Workboard, Messaging, Forge, Gateway, Skillstore, Router.
2. Record sign-in, identity, project context.
3. Return to Manager.

### Pass criteria

- Link target correct; sign-in expectation stated before click.
- Identity/project context preserved where integration exists.

### Fail criteria

- Click starts second sign-in with no hint.
- App link opens wrong resource/origin.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
