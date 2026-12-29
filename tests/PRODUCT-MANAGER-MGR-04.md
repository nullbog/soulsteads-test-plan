---
type: "Soulsteads Test Case"
title: "PRODUCT-MANAGER-MGR-04: Native app handoff"
description: "Executable Soulsteads test case PRODUCT-MANAGER-MGR-04."
tags: ["soulsteads", "test-case", "manager", "browser"]
timestamp: "2026-12-24T23:04:00Z"
x-soulsteads-test-id: "PRODUCT-MANAGER-MGR-04"
x-soulsteads-source: "products/manager.md"
x-soulsteads-phase: "manager"
x-soulsteads-order: 198
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: ["PRODUCT-MANAGER-MGR-03"]
x-soulsteads-evidence: ["screenshot", "dom-snapshot", "console-log", "observed-result"]
x-soulsteads-products: ["Manager", "Workboard", "Messaging", "Forge", "Gateway", "Skillstore", "Model Router"]
x-soulsteads-role: "Manager owner opening a registered native app with its documented account"
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# PRODUCT-MANAGER-MGR-04: Native app handoff

Source: [products/manager.md](../products/manager.md)

Depends on: [PRODUCT-MANAGER-MGR-03](PRODUCT-MANAGER-MGR-03.md)

**Related journey:** [MGR-04](../tests/MGR-04.md) (same user capability, independently scoped product check).

**User job:** Open team tools from Manager.

**Human gate:** true (external accounts, network/host changes and consequential actions always require explicit authorization; only benign disposable fixtures).

**Products:** Manager, Workboard, Messaging, Forge, Gateway, Skillstore, Model Router

**Role:** Manager owner opening a registered native app with its documented account

**Severity:** P1

### Preconditions / fixtures

- Local and authorized optional remote test Manager, real supported native apps registered with known host/product URLs and disposable independent accounts. Independently run the named product in its own isolated state using its actual documented entrypoint, not a previous composite journey result.
- Record exact release asset digest or source SHA, product and platform, role, fixture ID, and actual desktop/mobile or CLI lane before testing. No production records, credentials or external effects.

### Steps

1. In Manager Applications inspect Workboard, Messaging, Forge, Gateway, Skillstore and Router entries where actual fixture services are ready; record exact registered identity
2. Select each entry and inspect expected target, host, scope and sign-in requirement before opening
3. Follow launch link, verify actual native app origin and role/project/object where applicable; complete only documented native login or supported explicit app binding
4. Refresh and sign out of native app; reopen through Manager and compare native versus Manager session state
5. On approved remote device repeat launch using documented private route; confirm it reaches server rather than client-local localhost
6. Stop one test native service, observe accurate status, restore and return to Manager without losing inventory
7. Repeat or reopen the named product result independently; compare its own status/fixture IDs with evidence and record any integration not provided by this product.

### Expected results

1. Each ready fixture application's list entry identifies the exact registered object and native product in the tested build.
2. The launch action exposes the intended host or origin and the documented app-specific access or sign-in requirement.
3. The link reaches the actual native origin and intended supported role, workspace or object after the documented native login.
4. Refresh and native sign-out follow the native session rules. Returning through Manager reflects the observed Manager and app identities independently.
5. From the approved remote device the documented private route reaches the server's native service and produces the expected fixture response.
6. The stopped service is shown as unavailable or stale. After restoring it, Manager retains the same inventory item and the native app is reachable again.
7. A fresh launch starts from the same inventory object and resolves to the recorded native service. Manager availability and native sign-in have separate observations.

### Negative / recovery cases

- Stop one disposable native service and try its documented launch. Record the unavailable result for that app, then restore it and confirm the same registered entry reaches its native sign-in screen.
- Use only the named ordinary error, unsupported case, cancel, invalid input or controlled fixture interruption. Verify the actual reason/outcome and restore fixture through documented supported steps. Do not loosen authentication, sandbox, trust or permissions to obtain a pass.
- Keep released, exact source, synthetic and real-device lanes separate; a missing desired feature is a target failure, an unavailable prerequisite is blocked.

### Pass criteria

- Correct native app and origin; separate sign-in and documented integrations clear
- Role/project context preserved only where designed; no assumed universal SSO
- Unavailable app and remote target behavior reflect real native state; recovery returns same resource
- Independent product-level outcome and evidence recorded under this variant ID.

### Fail criteria

- Wrong app/host or client-local localhost link; hidden secondary sign-in
- False healthy status or unexpected credential reuse
- Composite journey result substituted for this product’s own observed outcome.
- An applicable required action or criterion has no actual corresponding observation, or the evidence belongs to another build/role/fixture.

### Blocked criteria

- Actual supported runtime, fixture role/device/approval or required dependency missing; state exact lane and missing prerequisite. No blocked-as-pass.

### Evidence

- Registered app/target matrix, actual native identity and sign-in/out screenshots, remote lane and outage/recovery. Record independent product fixture/run ID.
- Record exact artifact or build provenance, timestamp, observable expected versus actual result and evidence links; redact tokens, keys, passwords and personal data.

### Cleanup

- Restore/dispose only authorized test fixtures after recording evidence; preserve prior real data and settings.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
