---
type: "Soulsteads Test Case"
title: "PRODUCT-MANAGER-MGR-05: Software, MCP, Vault"
description: "Executable Soulsteads test case PRODUCT-MANAGER-MGR-05."
tags: ["soulsteads", "test-case", "manager", "journey"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MANAGER-MGR-05"
x-soulsteads-source: "products/manager.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 199
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: ["PRODUCT-MANAGER-MGR-04"]
x-soulsteads-evidence: ["log", "screenshot"]
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MANAGER-MGR-05: Software, MCP, Vault

Source: [products/manager.md](../products/manager.md)

Depends on: [PRODUCT-MANAGER-MGR-04](PRODUCT-MANAGER-MGR-04.md)

**Related journey:** [MGR-05](../tests/MGR-05.md) (same user capability, independently scoped product check).

**User job:** Install/check tools and store secrets safely.

### Steps

1. Open Software with one local machine.
2. Check local installs.
3. Open MCP Registry empty state.
4. Create Vault passphrase.

### Pass criteria

- Catalog snapshot vs installed version labeled.
- One-machine check prerequisite defaulted/explicit.
- MCP empty state gives enrollment next step.
- Vault has confirm passphrase and loss warning.

### Fail criteria

- Check buttons disabled with unclear prerequisite.
- MCP observation implies protocol verification.
- Vault passphrase typo can lock credentials.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
