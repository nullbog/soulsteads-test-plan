---
type: "Soulsteads Test Case"
title: "PRODUCT-MANAGER-MGR-05: Software, MCP, Vault"
description: "Executable Soulsteads test case PRODUCT-MANAGER-MGR-05."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MANAGER-MGR-05"
x-soulsteads-source: "products/manager.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 199
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-MANAGER-MGR-04"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Manager"]
x-soulsteads-role: "Local owner inspecting software, MCP enrollment and Vault setup"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MANAGER-MGR-05: Software, MCP, Vault

Source: [products/manager.md](../products/manager.md)

Depends on: [PRODUCT-MANAGER-MGR-04](PRODUCT-MANAGER-MGR-04.md)

**Related journey:** [MGR-05](../tests/MGR-05.md) (same user capability, independently scoped product check).

**User job:** Install/check tools and store secrets safely.

**Human gate:** true (real accounts, host/network changes or external and consequential actions always require explicit approval).

**Products:** Manager

**Role:** Local owner inspecting software, MCP enrollment and Vault setup

**Severity:** P1

### Preconditions / fixtures

- Actual Manager with one owned test host, exact source Software or released Setup lane, approved local staged fixture asset/receipt where supported, empty MCP Registry and disposable Vault with dummy credential. Run this standalone product variant independently and record its own fixture, role, exact result and evidence; no composite-result substitution.
- Record exact release digest/source SHA, product/role, platform/viewport and fixture identity before the run.

### Steps

1. Open Software with one local machine.
2. Check local installs.
3. Open MCP Registry empty state.
4. Create Vault passphrase.

### Expected results

1. Software displays the single local machine as the applicable target and distinguishes catalog versions from installed state.
2. The installed check reports actual local versions or missing product status for that target.
3. An empty MCP Registry explains that no entries are enrolled and offers the documented next action.
4. Vault setup confirms both passphrase fields, shows the consequence of losing it and completes fixture initialization when valid.

### Negative / recovery cases

- Cancel staged install/credential preview, inspect unchanged state; verify ordinary mismatched passphrase feedback without storing real secret, correct then lock/unlock. Unsupported MCP capability not assumed from observed port.

### Pass criteria

- Catalog snapshot vs installed version labeled.
- One-machine check prerequisite defaulted/explicit.
- MCP empty state gives enrollment next step.
- Vault has confirm passphrase and loss warning.

### Fail criteria

- Check buttons disabled with unclear prerequisite.
- MCP observation implies protocol verification.
- Vault passphrase typo can lock credentials.

### Blocked criteria

- Supported staged archive/service, local Vault fixture or MCP test server unavailable; no production credentials or claimed released feature based on source.

### Evidence

- Catalog vs actual installed version/path/checksum, MCP observation vs verification, Vault blank/locked/unlocked UI, dummy label only and cancel receipt.
- Capture redacted actual observations and exact build/fixture/role, not screenshots alone.

### Cleanup

- Lock test Vault, remove only dummy entries with fixture owner authorization, stop test services.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
