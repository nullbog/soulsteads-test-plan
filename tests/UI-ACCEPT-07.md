---
type: "Soulsteads Test Case"
title: "UI-ACCEPT-07: Manager-led staged installation for every product"
description: "Executable Soulsteads test case UI-ACCEPT-07."
tags: ["soulsteads", "test-case", "ui-first-acceptance", "browser"]
timestamp: "2026-12-24T23:15:00Z"
x-soulsteads-test-id: "UI-ACCEPT-07"
x-soulsteads-source: "journeys/29-ui-first-acceptance.md"
x-soulsteads-phase: "ui-first-acceptance"
x-soulsteads-order: 221
x-soulsteads-automation-class: "browser"
x-soulsteads-human-gate: true
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Manager", "Messaging", "Workboard", "Router", "Harness", "Gateway", "Forge", "Computer", "Home", "Skillstore", "ACP", "Chat Connector", "Forge Plugins"]
x-soulsteads-role: "Owner on clean supported test host."
x-soulsteads-severity: "P0"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
---

# UI-ACCEPT-07: Manager-led staged installation for every product

Source: [journeys/29-ui-first-acceptance.md](../journeys/29-ui-first-acceptance.md)

**User job:** Choose a product in Software and know whether it is installed, configured, running and usable.

**Products:** Manager, Messaging, Workboard, Router, Harness, Gateway, Forge, Computer, Home, Skillstore, ACP, Chat Connector, Forge Plugins

**Role:** Owner on clean supported test host.

**Human gate:** true (all external accounts, network changes, installs outside fixtures and real mutations require explicit approval regardless of this flag).

**Automation class:** browser

**Severity:** P0

### Preconditions / fixtures

- Actual installed Manager build provenance: public v0.2.0 uses Setup/access-key and prepared Skillstore exception; current source may support staged native packages. A source version string alone is insufficient.
- For each product verify published artifact/maturity, platform, package digest and prerequisites; distinct outcomes CLI, service, library, preview or no package. Stage only owner-reviewed exact test artifacts.

### Steps

1. From Manager Overview open Software or Setup as provided by exact build. Inspect all product rows, platform suitability, version, target host, available action and docs link.
2. Select Messaging, inspect staged install preview and target; cancel once and verify no new package receipt. With approval, stage/confirm exact supported release; compare receipt binary path/version/digest with actual executable.
3. Repeat supported install for Workboard, Router, Harness, Gateway, Forge and Computer. For Home/Skillstore stable Python, ACP CLI, Chat Connector library and Forge Plugins source example, check actual support; use documented route if Manager offers only references. Record separate desired Manager onboarding failure instead of pretending these are installed.
4. Open each installed item and identify next setup action; verify install receipt is not marked configured, running, signed in or first success. Collect required dependency guidance (model, PostgreSQL, container engine, etc.).
5. Complete ordinary setup for products via documented route; register service/reporting as applicable. Check actual service and app access independently.
6. Rerun check on same installed package; expected no duplicate install or state loss. Close Manager and use independently installed tools to verify standalone behavior.


### Expected results

1. The exact build’s catalog identifies product availability, platform, version, host, action and documentation.
2. Messaging cancel creates no receipt; the approved staged package receipt matches the executable and digest.
3. Each supported product’s actual install is recorded; reference-only or unsupported onboarding remains an explicit gap.
4. Installed items identify their next prerequisites without claiming configuration, runtime or first-use success.
5. Documented setup is followed by independent service and app access checks.
6. A repeat check avoids duplicate installation or lost state, and the independently installed tools remain usable without Manager.

### Negative / recovery cases

- Unavailable platform or missing staged archive: actionable status, no automatic download, broad credential use or mutation.
- Do not mark public release capable solely because source code or staged receipt exists. No real agent/service installs outside fixtures.

### Pass criteria

- Per product, exact receipt matches actual expected artifact or unsupported/library/preview state is explicit.
- Manager labels catalog, installed, configured, running and first success separately; exported links match release.
- Desired one-console onboarding pass requires every promised supported step through Manager or a clear explicit owner handoff, then actual product first use; missing feature remains fail for target.

### Fail criteria

- Package-only marked ready, unsupported product offered as installable, wrong target or version, unclear prerequisites, duplicate mutation, or a release-only user cannot find next step.

### Blocked criteria

- Unavailable artifact, supported machine, or approved installation; distinguish not-shipped desired feature from environment blocker.

### Evidence

- Matrix of 13 products/actual build, target/receipt path and digest, before/after screens, approval/cancel record, service readiness and later first-use evidence links.
- Record test ID, exact app build/release digest, environment, role, timestamps, actual observed result versus expected, and artifact links. Never include raw credentials or screenshots containing secrets.

### Cleanup

- Keep fixtures for chained product tests; dispose of test installations after evidence review.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
