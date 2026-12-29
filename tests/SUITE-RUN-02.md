---
type: "Soulsteads Test Case"
title: "SUITE-RUN-02: Open product applications and opt out selectively"
description: "Executable Soulsteads test case SUITE-RUN-02."
tags: ["soulsteads", "test-case", "31-container-installation", "browser"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "SUITE-RUN-02"
x-soulsteads-source: "journeys/31-container-installation.md"
x-soulsteads-phase: "31-container-installation"
x-soulsteads-order: 255
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["ACP", "Agent Computer", "Agent Forge", "Agent Gateway", "Harness", "Agent Home", "Agent Manager", "Agent Messaging", "Agent Skillstore", "Agent Workboard", "Chat Connector", "Model Router"]
x-soulsteads-role: "Local fixture owner and independent reviewer using a disposable engine and an isolated browser."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["docker", "podman"], "required_receipts": ["dedicated-engine", "private-owner-browser", "operator-access", "inventory-links"], "required_roles": ["owner", "reviewer"], "required_build_keys": ["suite"], "variant_is_lane": true, "lane_build": true}
x-soulsteads-variants: ["docker", "podman"]
---

# SUITE-RUN-02: Open product applications and opt out selectively

Source: [journeys/31-container-installation.md](../journeys/31-container-installation.md)

**User job:** Reach each product from Manager and hide optional browser interfaces independently.

**Products:** ACP, Agent Computer, Agent Forge, Agent Gateway, Harness, Agent Home, Agent Manager, Agent Messaging, Agent Skillstore, Agent Workboard, Chat Connector, Model Router

**Role:** Local fixture owner and independent reviewer using a disposable engine and an isolated browser.

**Human gate:** false

**Automation class:** browser

**Severity:** P0

**Variants:** docker, podman

### Preconditions / fixtures

- Use a clean local Linux host-network project with ten reserved ports, authenticated product fixtures and sandboxed Chromium. Start with UI variables unset.
- Create a first Messaging enrollment code privately with the service stopped. Provision a separate Manager owner after startup. Keep one harmless durable record per supported product.

### Steps

1. Visit Manager, create its account and open **Applications**. Open every generated link and capture each destination and page title.
2. Authenticate in each product, perform the harmless operation in the standalone table and sign out. Refresh each protected resource.
3. Recreate with `SOULSTEADS_WEB_UI=false`. Check Manager, the six original UI URLs and a supported protected API for each active service.
4. Recreate with the global setting still false and only `SOULSTEADS_MESSAGING_WEB_UI=true`. Reopen Manager and Messaging.
5. Remove both overrides and recreate. Repeat with a harmless custom Manager inventory entry on a separate copy.

### Expected results

1. Six visible applications open as separate product pages. Router opens the dashboard, Gateway opens `/console` and Messaging opens the authenticated Workspace. No link includes a credential.
2. Each app applies its native authentication rules and presents the expected product record. Signing out removes access through that session.
3. Manager remains available with no generated optional app links. Router dashboard and connector-free Messaging listeners are absent. Other web routes are unavailable while protected APIs retain access checks.
4. Only the Messaging app link returns. The previously enrolled owner can read the retained conversation. Disabled UI routes remain unavailable.
5. Default interfaces and previous records return. Operator-edited inventory is preserved and the operator is told to maintain its links.

### Negative / recovery cases

- Use an invalid boolean on a test-only start. Startup must fail clearly without rotating credentials. Restore the original mode and verify the saved login.

### Pass criteria

- Every generated link reaches the intended current interface. The Manager exception, granular overrides, protected APIs and custom inventory all survive recreation.

### Fail criteria

- A disabled UI still answers, a generated app points to an inactive listener, a sign-in boundary disappears or a user customization is overwritten.

### Blocked criteria

- Browser or credential fixtures, a required service or the intended native Linux host-network environment is missing.

### Evidence

- Sanitized navigation screenshots, URL paths and status table for each mode, per-product record digests and retained login evidence.

### Cleanup

- Sign out of each application, restore default overrides, stop the project and remove only its test state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
