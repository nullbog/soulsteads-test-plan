---
type: "Product Test Surface"
title: "Agent Manager web UI \u2014 focused test surface"
description: "Soulsteads test plan concept: Agent Manager web UI \u2014 focused test surface."
tags: ["soulsteads", "test-plan", "products"]
timestamp: "2026-12-24T23:02:00Z"
x-soulsteads-path: "products/manager-web-ui.md"
---

# Agent Manager web UI — focused test surface

Manager web UI should be tested as the suite control plane: sign-in/enrollment, Overview, Agents, Machines, Storage, Containers, Services, Applications, Software, MCP Registry, Hermes, OpenClaw, Activity, Vault, Setup, native app handoff, mobile, accessibility, and health truth.

## Core UI contract

- Identity/session/role visible; sign-out and expiry clear.
- Navigation grouped with attention badges; primary next action not buried.
- Health states consistent: reachable, observed, controlled, stale, needs setup, unavailable.
- Findings explain expected marker/path/port/service, cause, fix, retry safety.
- Setup generates only valid policy/config and previews diff/validation.
- Software distinguishes catalog, staged, configured, running, verified.
- Applications warn native sign-in/session remains separate.
- Vault passphrase creation confirms and warns loss; unlock/lock state clear.
- Activity states Manager-only vs suite-wide audit scope.
- Mobile supports approve/review/status/repair decisions.
- Keyboard/screen reader names contextual; focus returns after dialogs/rerenders.

## Pass criteria

- Repository structure, links, test index, and coverage matrix are complete and current.
- Every named test/checklist/doc/template/reference file contains pass and fail criteria.

## Fail criteria

- Any file lacks pass/fail criteria, links break, or index/coverage omits named tests.
- Known failures are presented as passes without retest evidence.
