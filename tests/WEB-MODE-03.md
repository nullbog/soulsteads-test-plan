---
type: "Soulsteads Test Case"
title: "WEB-MODE-03: Explicit listener exceptions and connector continuity"
description: "Executable Soulsteads test case WEB-MODE-03."
tags: ["soulsteads", "test-case", "32-web-ui-controls", "journey"]
timestamp: "2026-12-29T04:00:00Z"
x-soulsteads-test-id: "WEB-MODE-03"
x-soulsteads-source: "journeys/32-web-ui-controls.md"
x-soulsteads-phase: "32-web-ui-controls"
x-soulsteads-order: 256
x-soulsteads-automation-class: "journey"
x-soulsteads-human-gate: false
x-soulsteads-depends-on: []
x-soulsteads-evidence: ["screenshot", "observed-result", "build-provenance", "redacted-log"]
x-soulsteads-products: ["Messaging", "Chat Connector", "Agent Manager", "Agent Computer"]
x-soulsteads-role: "Local fixture operator; for Computer, an authorized viewer and a separate synthetic agent session."
x-soulsteads-severity: "P1"
x-soulsteads-fixture-preflight-required: true
x-soulsteads-result-schema: "templates/harness-test-task.md"
x-soulsteads-fixture-requirements: {"allowed_lanes": ["local", "docker", "podman"], "required_receipts": ["listener-mode", "service-dependency", "access-control", "private-product-state"], "required_roles": ["operator"], "required_build_keys": [], "variant_build": true}
x-soulsteads-variants: ["messaging", "chat-connector", "manager", "computer"]
---

# WEB-MODE-03: Explicit listener exceptions and connector continuity

Source: [journeys/32-web-ui-controls.md](../journeys/32-web-ui-controls.md)

**User job:** Understand the products whose web listener or UI opt-out has a different lifecycle.

**Products:** Messaging, Chat Connector, Agent Manager, Agent Computer

**Role:** Local fixture operator; for Computer, an authorized viewer and a separate synthetic agent session.

**Human gate:** false

**Automation class:** journey

**Severity:** P1

**Variants:** messaging, chat-connector, manager, computer

### Preconditions / fixtures

- Messaging has a configured runnable synthetic chat connector and local mock backend; also prepare a separate no-connector configuration. Never send to a real external chat account. The Chat Connector variants use the documented WebChat and approval developer fixtures, not an assumed standalone production server.
- Manager uses a clean private local fixture and its documented explicit console command. Computer uses a disposable workspace, local fixture page and private viewer key, with the documented browser and runtime prerequisites.

### Steps

1. For Messaging, start a configured Workspace normally and verify its browser listener; restart with each documented disable mechanism and perform a harmless synthetic connector round trip.
2. For Messaging, use the no-connector configuration with the UI disabled and run the documented startup validation. Re-enable the UI with the original fixture and check its normal access and retained state.
3. Start each documented Chat Connector WebChat/approval fixture normally, interact with its local UI, then run it with the flag and with the false environment value.
4. Start Manager only through its documented explicit console path, sign in and inspect its private fixture; compare its existing behavior with and without the suite environment setting without assuming a new Manager opt-out.
5. Start Computer without its viewer option and verify no viewer was requested. In a separate supported run, explicitly enable the viewer with its required private key and browser permission, then open the actual managed tab.
6. Restart or close each fixture by its documented route and verify its own expected state and identity; record any unavailable prerequisite as blocked.

### Expected results

1. Messaging normally serves its Workspace, while disabled mode opens no Workspace listener and the runnable synthetic connector still delivers its fixture reply.
2. The no-connector disabled configuration is refused with an actionable startup result; re-enabling restores the native UI and documented retained state.
3. Each developer fixture serves its normal local UI by default and exits cleanly without binding a port when disabled; an embedding application retains responsibility for its own listener.
4. Manager's explicit console and native sign-in behave according to its existing documented exception; no undocumented suite toggle is claimed.
5. Computer's viewer is absent until explicitly requested; the enabled viewer requires its private key and shows the actual managed browser session.
6. Each product follows its own documented shutdown/restart contract without inventing a shared session or server behavior.

### Negative / recovery cases

- Check invalid UI setting on a disposable Messaging or fixture startup. Do not weaken the Computer key, browser permission or Manager authentication.
- A real external provider, unsupported container runtime or absent managed browser is not replaced by a fake passing result.

### Pass criteria

- Each exception is tested according to its actual listener lifecycle and the synthetic connector or viewer evidence is real for that variant.

### Fail criteria

- A disabled listener binds, a connector-only service falsely reports success without a runnable connector, or Manager/Computer is assigned an invented default or authority.

### Blocked criteria

- A supported synthetic connector, local backend, managed browser, private viewer or required runtime is unavailable.

### Evidence

- Redacted process/listener observations, fixture transcript or viewer screenshot, product/build identity and documented startup outcome.

### Cleanup

- Stop the synthetic connectors, browsers and services and remove only their disposable credentials and state.

### Result

- [ ] Pass
- [ ] Fail
- [ ] Blocked
- Evidence:
- Notes:
